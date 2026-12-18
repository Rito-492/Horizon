"""Actions-only diagnostics. Keep operational details out of the public digest."""

from contextlib import contextmanager
from html import escape
import logging
import os
from pathlib import Path
import re
from time import perf_counter
from typing import TYPE_CHECKING

from .ai.tokens import get_usage_snapshot

if TYPE_CHECKING:
    from .ai.score_cache import ScoreCache
    from .models import ContentItem
    from .orchestrator import FetchReport

logger = logging.getLogger(__name__)


def _label(value: str, limit: int) -> str:
    # Public Actions summaries accept Markdown. Only display short, inert labels.
    value = value[:limit + 256]
    text = re.sub(r"(?i)https?://\S+|www\.\S+|\S+@\S+|(?:sk-|ghp_|github_pat_)\S+", "…", value)
    text = " ".join(text.split())[:limit]
    return escape(text).replace("|", "&#124;").replace("`", "&#96;").replace("[", "&#91;").replace("@", "&#64;")


def _selection_rows(items):
    yield "| 来源 | 标题 | 模型分类 | 评分 | 处理结果 |"
    yield "|---|---|---|---:|---|"
    for item in sorted(items, key=lambda i: not (i.metadata.get("priority") or i.metadata.get("category") == "arch")):
        meta = item.metadata
        source = meta.get("feed_name") or item.source_type.value
        analysis = item.processing.analysis if item.processing else None
        section = analysis.section if analysis and analysis.section else "—"
        score = analysis.score if analysis and analysis.score is not None else "—"
        decision = meta.get("decision", "未完成")
        if decision.startswith("入选：") and meta.get("section"):
            decision += " · " + meta["section"]
        yield f"| {_label(source, 48)} | {_label(item.title, 100)} | {section} | {score} | {decision} |"


class RunMetrics:
    def __init__(self):
        self.stages = []
        self.selection: list["ContentItem"] = []

    @contextmanager
    def stage(self, name: str):
        before = get_usage_snapshot()
        start = perf_counter()
        try:
            yield
        finally:
            after = get_usage_snapshot()
            self.stages.append((name, perf_counter() - start,
                                after.total_input_tokens - before.total_input_tokens,
                                after.total_output_tokens - before.total_output_tokens))

    def publish(self, cache: "ScoreCache | None", report: "FetchReport | None") -> None:
        path = os.getenv("GITHUB_STEP_SUMMARY")
        if not path:
            return
        lines = ["## Horizon 运行统计", ""]
        if cache is not None:
            total = cache.hits + cache.misses
            rate = cache.hits / total if total else 0
            lines.append(f"评分缓存命中 **{cache.hits}/{total}** ({rate:.1%})，新增有效评分 {cache.writes} 条。")
        else:
            lines.append("本次未启用评分缓存。")
        lines.extend(["", "| 阶段 | 耗时 (s) | 输入 Token | 输出 Token |",
                      "|---|---:|---:|---:|"])
        for name, elapsed, inputs, outputs in self.stages:
            lines.append(f"| {name} | {elapsed:.1f} | {inputs} | {outputs} |")
        if report:
            lines.extend(["", "### 信息源健康状况", "", "| 采集器 | 来源 | 状态 | 采集条数 |", "|---|---|---|---:|"])
            for outcome in report.outcomes:
                feeds = outcome.feeds or [("—", outcome.status, len(outcome.items))]
                for label, status, count in feeds:
                    # Only configured names and counters; never feed URLs or failure text.
                    name = re.sub(r"[^\w ./·—（）'-]", " ", label)[:96]
                    lines.append(f"| {outcome.source_name} | {name} | {status} | {count} |")
        if self.selection:
            lines.extend(["", "<details><summary>逐条选稿记录（重点订阅在前）</summary>", ""])
            size = 0
            for row in _selection_rows(self.selection):
                size += len(row.encode("utf-8")) + 1
                if size > 800_000:
                    lines.extend(["", "记录过长，后续条目已省略。"])
                    break
                lines.append(row)
            lines.extend(["", "</details>"])
        try:
            with Path(path).open("a", encoding="utf-8") as stream:
                stream.write("\n".join(lines) + "\n")
        except OSError:
            logger.warning("Unable to write Actions run summary.")
