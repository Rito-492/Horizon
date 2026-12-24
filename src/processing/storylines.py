"""Edition-only evidence checks and diversity ranking."""

from collections import Counter
import re

from bs4 import BeautifulSoup

from .subscriptions import priority

_RESPONSE = re.compile(
    r"坚决拥护|拥护.{0,32}(?:处分|决定|双开|开除)|表态支持|"
    r"(?:党组|常委会|会议).{0,16}(?:传达学习|学习贯彻|传达贯彻|以案为鉴)"
)
_ACTION = re.compile(
    r"审议通过|表决通过|正式(?:出台|发布|实施|施行|生效)|即日(?:起|生效)|"
    r"\d+月\d+日(?:起|实施|施行)|(?:出台|印发|公布|发布).{0,16}(?:新规|办法|条例|细则|方案)|"
    r"立案调查|提起公诉|正式起诉|判处|宣判|改判|撤销原判|更正|纠正"
)
_THIN = re.compile(
    r"(?:仅|只)(?:有|含|提供|见|给出|包含|依据|根据)?(?:新闻|报道|文章)?标题(?:信息)?[，。、；：\s]|"
    r"未提供正文|缺少正文|headline[- ]only|only (?:the )?headline (?:is )?available", re.I
)


def rejection(item):
    """Require affirmative evidence of a low-information story."""
    summary = item.processing.analysis.summary
    if item.url.host == "news.google.com":
        # Aggregator RSS descriptions often repeat the title and publisher as HTML.
        body = BeautifulSoup(item.content or "", "html.parser").get_text(" ", strip=True)
        headline, _, publisher = item.title.rpartition(" - ")
        rest = body.removeprefix(headline or item.title).strip(" -")
        if not rest or rest == publisher:
            return "信息不足：聚合页仅重复标题"
    if _THIN.search(summary + "。"):
        return "信息不足：仅有标题或缺少正文"
    text = item.title + "。" + summary
    if _RESPONSE.search(text) and not _ACTION.search(text):
        # A substantive original report may also mention a reaction.
        if not _RESPONSE.search(item.title) and re.search(r"被开除|被双开|移送.{0,12}起诉", item.title):
            return None
        return "信息不足：仅表态或传达"
    return None


def milestone(title):
    """Distinguish completed case milestones from the initial referral."""
    for stage, pattern in (
        ("appeal", r"二审|终审|改判|维持原判"),
        ("judgment", r"一审宣判|判处|获刑|判决|宣判"),
        ("indictment", r"提起公诉|正式起诉|被公诉"),
        ("discipline", r"开除党籍|双开|移送.{0,12}起诉"),
        ("investigation", r"立案调查|接受.{0,8}审查调查"),
    ):
        if re.search(pattern, title):
            return stage
    return None


def distinct_stages(*titles):
    return len({milestone(t) for t in titles} - {None}) > 1


def separate_stages(items, clusters):
    """Check connected components, including overlapping model groups."""
    for members in clusters:
        stages = {}
        for i in members:
            stages.setdefault(milestone(items[i].title), []).append(i)
        if len(stages.keys() - {None}) > 1:
            yield from stages.values()
        else:
            yield members


def annotate(items, groups):
    """Only accept disjoint groups of current indices. Never group on a name alone."""
    for item in items:
        item.metadata.pop("storyline", None)
    if not isinstance(groups, list):
        return
    for group in groups:
        if not isinstance(group, list) or not all(type(i) is int and 0 <= i < len(items) for i in group):
            continue
        if len(group) < 2 or len(set(group)) != len(group) or any("storyline" in items[i].metadata for i in group):
            continue
        for i in group:
            items[i].metadata["storyline"] = min(group)


def _features(item):
    # Only a soft penalty: shared names and tags do not prove duplication.
    title = item.title.casefold()
    words = set(re.findall(r"(?=([\u4e00-\u9fff]{2}))", title))
    words.update(re.findall(r"[a-z0-9][a-z0-9.+-]+", title))
    words.update("#" + t.casefold() for t in item.processing.analysis.tags)
    return words


class Diversity:
    """Greedy relevance minus maximum similarity to already admitted stories."""

    def __init__(self):
        self.counts = Counter()
        self.selected = []

    def add(self, item):
        key = item.metadata.get("storyline")
        if key is not None:
            self.counts[key] += 1
        self.selected.append(_features(item))

    def ranked(self, items, *, first=False):
        pool = [(item, _features(item)) for item in items]
        penalties = [0.0] * len(pool)
        seen = 0
        while pool:
            for other in self.selected[seen:]:
                for i, (_, words) in enumerate(pool):
                    overlap = len(words & other) / max(1, len(words | other))
                    penalties[i] = max(penalties[i], 12 * overlap)
            seen = len(self.selected)

            def rank(i):
                item = pool[i][0]
                related = self.counts[item.metadata.get("storyline")]
                return (priority(item) if first else 0,
                        (item.processing.analysis.points or 0) - max(penalties[i], 15 if related else 0))

            best = max(range(len(pool)), key=rank)
            item, _ = pool.pop(best)
            penalties.pop(best)
            yield item
