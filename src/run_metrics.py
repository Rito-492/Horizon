"""Actions-only diagnostics. Keep operational details out of the public digest."""

from collections import Counter
from contextlib import contextmanager
from html import escape
import logging
import os
from pathlib import Path
import re
from time import perf_counter
from typing import TYPE_CHECKING

from .ai.tokens import current_stage, get_usage_snapshot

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
    yield "| 来源 | 标题 | 模型分类 | 等级 | 处理结果 |"
    yield "|---|---|---|---:|---|"
    for item in items:
        meta = item.metadata
        source = meta.get("feed_name") or item.source_type.value
        analysis = item.processing.analysis if item.processing else None
        section = analysis.section if analysis and analysis.section else "—"
        score = getattr(analysis, "grade", "—")
        decision = meta.get("decision", "未完成")
        if decision.startswith("入选：") and meta.get("section"):
            decision += " · " + ("新闻" if getattr(analysis, "is_news", True) else "专题")
            decision += " · " + meta["section"] + " · " + meta.get("selection_pass", "首轮")
        yield f"| {_label(source, 48)} | {_label(item.title, 100)} | {section} | {score} | {decision} |"


def _score_summary(items, run, stories):
    labels = ("S", "A", "B", "C")
    scores = Counter()
    published = Counter(i.metadata.get("selection_pass", "首轮") for i in stories)
    by_section = Counter(i.metadata["section"] for i in stories)
    outcomes = Counter()
    for item in items:
        meta = item.metadata
        decision = meta.get("decision", "未完成")
        outcomes[decision.split("：", 1)[0]] += 1
        analysis = item.processing.analysis if item.processing else None
        if meta.get("edition_policy") and getattr(analysis, "grade", None):
            scores[analysis.grade] += 1

    yield "### 阅读等级与选稿"
    yield ""
    yield "| " + " | ".join(labels) + " |"
    yield "|" + "---:|" * len(labels)
    yield "| " + " | ".join(str(scores[b]) for b in labels) + " |"
    yield ""
    yield f"采集 {len(items)}，有效评分 {sum(scores.values())}，发布 {sum(published.values())}"
    yield ""
    yield " · ".join(f"{k} {published[k]}" for k in ("首轮", "补位"))
    yield ""
    yield " · ".join(f"{_label(k, 20)} {n}" for k, n in sorted(outcomes.items()))
    yield ""
    if run:
        yield (f"候选 {run['candidates']}，评分失败 {run['analysis_failures']}，"
               f"过线 {run['passed']}，候选池去重后 {run['deduplicated']}，"
               f"尝试生成 {run['attempted']}，摘要失败 {run['failed']}")
        yield ""
        yield "| 栏目 | 分类通过 | 达到最低等级 | 发布 |"
        yield "|---|---:|---:|---:|"
        for section, count in sorted(run["by_section"].items()):
            passed = run["passed_by_section"].get(section, 0)
            yield f"| {_label(section, 20)} | {count} | {passed} | {by_section[section]} |"


class RunMetrics:
    def __init__(self):
        self.stages = []
        self.selection: list["ContentItem"] = []
        self.run = None
        self.stories: list["ContentItem"] = []

    @contextmanager
    def stage(self, name: str):
        before = get_usage_snapshot()
        start = perf_counter()
        token = current_stage.set(name)
        try:
            yield
        finally:
            current_stage.reset(token)
            after = get_usage_snapshot()
            elapsed = perf_counter() - start
            inputs = after.total_input_tokens - before.total_input_tokens
            outputs = after.total_output_tokens - before.total_output_tokens
            for index, (stage, seconds, sent, received) in enumerate(self.stages):
                if stage == name:
                    self.stages[index] = (name, seconds + elapsed, sent + inputs, received + outputs)
                    break
            else:
                self.stages.append((name, elapsed, inputs, outputs))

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
            lines.extend(["", *_score_summary(self.selection, self.run, self.stories)])
            lines.extend(["", "<details><summary>逐条选稿记录</summary>", ""])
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
