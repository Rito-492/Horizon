"""Content analysis using AI."""

import asyncio
import json
import logging
from typing import List, Optional
from pydantic import ValidationError
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, MofNCompleteColumn
from tenacity import retry, retry_if_exception_type, retry_if_not_exception_type, stop_after_attempt, wait_exponential

from .client import AIClient
from .classifier import ContentClassifier
from .prompting.analysis import analysis_system_prompt, analysis_user_prompt
from .prompting.common import EVIDENCE_RULES, UNTRUSTED_INPUT_RULE
from .score_cache import ScoreCache
from .utils import gather_ai_tasks, parse_json_response
from .errors import AIProviderUnavailableError
from ..models import ClassificationResult, ContentAnalysis, ContentItem, EditionAnalysis, ProcessingResult
from ..processing.content import select_content, split_content
from ..processing.profiles import ProfileRegistry
from ..processing.editions import POLICY

logger = logging.getLogger(__name__)
GRADE_BATCH_SIZE = 6


class ContentAnalyzer:
    """Analyzes content items using AI to determine importance."""

    def __init__(
        self,
        ai_client: AIClient,
        profiles: ProfileRegistry,
        console: Optional[Console] = None,
        *,
        concurrency: int = 1,
        throttle_sec: float = 0.0,
        score_cache: ScoreCache | None = None,
        preferences: str = "",
    ):
        self.preferences = preferences
        self.score_cache = score_cache
        self.client = ai_client
        self.profiles = profiles
        self.classifier = ContentClassifier(ai_client, profiles)
        self.console = console or Console(stderr=True)
        self.concurrency = max(concurrency, 1)
        self.throttle_sec = max(throttle_sec, 0.0)

    @staticmethod
    def _parse_json_response(response: str) -> Optional[dict]:
        """Try multiple strategies to extract a JSON object from an AI response.

        Returns the parsed dict, or None if all strategies fail.
        """
        return parse_json_response(response)

    async def analyze_batch(self, items: List[ContentItem]) -> List[ContentItem]:
        if items and all(item.metadata.get("edition_policy") for item in items):
            await self._grade_edition(items)
            return items

        semaphore = asyncio.Semaphore(self.concurrency)

        async def _process(item: ContentItem, index: int, progress_task) -> ContentItem:
            async with semaphore:
                try:
                    await self._analyze_item(item)
                except AIProviderUnavailableError:
                    raise
                except Exception as e:
                    logger.error("Error analyzing item %s: %s", item.id, e)
                    if item.processing:
                        item.processing.analysis = ContentAnalysis(
                            score=None,
                            reason="Analysis failed",
                            summary=item.title,
                        )
                if self.throttle_sec > 0 and index < len(items) - 1:
                    await asyncio.sleep(self.throttle_sec)
            progress.advance(progress_task)
            return item

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            MofNCompleteColumn(),
            transient=True,
            console=self.console,
        ) as progress:
            task = progress.add_task("Analyzing", total=len(items))
            coros = [
                _process(item, i, task) for i, item in enumerate(items)
            ]
            analyzed_items = await gather_ai_tasks(coros)

        return analyzed_items

    async def _grade_edition(self, items: list[ContentItem]) -> None:
        """Cache each article independently. Only send misses, six per request."""
        system = f"{UNTRUSTED_INPUT_RULE}\n{EVIDENCE_RULES}\n{POLICY}\n\n{self.preferences}"
        pending = []
        for item in items:
            # Existing consumers use profile for attribution and article IDs only.
            profile = item.profile if isinstance(item.profile, str) else None
            if not profile or profile == "auto":
                profile = self.profiles.default_profile
            item.processing = ProcessingResult(classification=ClassificationResult(
                profile=profile, method="source_override"))
            limit = 12000 if profile == "tech-blog" else 6000
            prompt = self._item_prompt(item, limit, "head-middle-tail")
            prompt += f"\nFeed: {item.metadata.get('feed_name', '')}\nPublished: {item.published_at.isoformat()}"
            key = None
            if self.score_cache:
                key = self.score_cache.fingerprint(profile, system, prompt)
                cached = self.score_cache.get(key)
                if cached is not None:
                    item.processing.analysis = cached
                    continue
            pending.append((item, key, prompt))

        semaphore = asyncio.Semaphore(self.concurrency)

        async def process(start):
            async with semaphore:
                batch = pending[start:start + GRADE_BATCH_SIZE]
                results = {}
                if len(batch) > 1:
                    try:
                        response = await self.client.complete(
                            system=system + (
                                '\nGrade each input independently. Return a JSON object keyed by '
                                'the exact input IDs, e.g. {"i0": {<grade fields>}, "i1": {...}}.'
                            ),
                            user=json.dumps({f"i{i}": prompt for i, (_, _, prompt) in enumerate(batch)},
                                            ensure_ascii=False),
                        )
                        results = parse_json_response(response) or {}
                    except AIProviderUnavailableError:
                        raise
                    except Exception as exc:
                        logger.warning("Batch grading failed, retrying individually: %s", exc)

                for i, (item, key, prompt) in enumerate(batch):
                    try:
                        raw = results.get(f"i{i}")
                        grade = None
                        if raw is not None:
                            try:
                                grade = EditionAnalysis.model_validate(raw)
                            except ValidationError:
                                pass  # Repair just this item without repeating valid siblings.
                        if grade is None:
                            grade = await self._request_analysis(system, prompt, edition=True)
                        if grade is not None:
                            item.processing.analysis = grade
                            if self.score_cache and key:
                                self.score_cache.put(key, grade)
                    except AIProviderUnavailableError:
                        raise
                    except Exception as exc:
                        logger.error("Could not grade %s: %s", item.id, exc)
                if self.throttle_sec and start + len(batch) < len(pending):
                    await asyncio.sleep(self.throttle_sec)

        await gather_ai_tasks([process(i) for i in range(0, len(pending), GRADE_BATCH_SIZE)])

    async def _analyze_item(self, item: ContentItem) -> None:
        profile = await self.classifier.resolve(item)
        item.processing.artifacts.clear()
        settings = profile.definition.content
        prompt = self._item_prompt(item, settings.analysis_max_chars, settings.sampling)
        result = await self._request_analysis(analysis_system_prompt(profile), prompt, edition=False)
        item.processing.analysis = result or ContentAnalysis(
            score=None, reason="Analysis response parse failed", summary=item.title,
        )

    @staticmethod
    def _item_prompt(item, max_chars, sampling):
        content_parts = split_content(item.content)
        selected_content = select_content(
            content_parts.main,
            max_chars,
            sampling,
        )
        content_section = f"Content: {selected_content}" if selected_content else ""

        # Prepare discussion section (comments, engagement)
        discussion_parts = []
        if content_parts.comments:
            discussion_parts.append(
                f"Community Comments:\n{content_parts.comments[:1500]}"
            )

        meta = item.metadata
        engagement_items = []
        if meta.get("score"):
            engagement_items.append(f"score: {meta['score']}")
        if meta.get("descendants"):
            engagement_items.append(f"{meta['descendants']} comments")
        if meta.get("favorite_count"):
            engagement_items.append(f"{meta['favorite_count']} likes")
        if meta.get("retweet_count"):
            engagement_items.append(f"{meta['retweet_count']} retweets")
        if meta.get("reply_count"):
            engagement_items.append(f"{meta['reply_count']} replies")
        if meta.get("view_count"):
            engagement_items.append(f"{meta['view_count']} views")
        if meta.get("upvote_ratio"):
            engagement_items.append(f"upvote ratio: {meta['upvote_ratio']:.0%}")
        if engagement_items:
            discussion_parts.append(f"Engagement: {', '.join(engagement_items)}")
        if meta.get("discussion_url"):
            discussion_parts.append(f"Discussion: {meta['discussion_url']}")
        if meta.get("community_note"):
            discussion_parts.append(f"Community Note: {meta['community_note']}")

        discussion_section = "\n".join(discussion_parts) if discussion_parts else ""

        return analysis_user_prompt(item, content_section, discussion_section)

    @retry(
        retry=retry_if_exception_type(Exception) & retry_if_not_exception_type(AIProviderUnavailableError),
        stop=stop_after_attempt(3),
        wait=wait_exponential(min=2, max=10)
    )
    async def _request_analysis(self, system: str, user_prompt: str, *, edition: bool):
        # Get AI completion
        response = await self.client.complete(
            system=system,
            user=user_prompt,
        )

        result, failure = self._validate_analysis_response(response, edition=edition)
        if result is None:
            repair_response = await self.client.complete(
                system=system,
                user=(
                    user_prompt
                    + "\n\nYour previous response did not satisfy the output contract "
                    f"({failure}). Analyze the item again and return only the required JSON object."
                ),
                temperature=0,
            )
            result, failure = self._validate_analysis_response(repair_response, edition=edition)

        if result is None:
            logger.warning("Invalid analysis after repair: %s", failure)
        return result

    @classmethod
    def _validate_analysis_response(
        cls,
        response: str,
        *,
        edition: bool = False,
    ) -> tuple[Optional[ContentAnalysis], str]:
        parsed = cls._parse_json_response(response)
        if not isinstance(parsed, dict):
            return None, "response was not a JSON object"
        try:
            if edition:
                result = EditionAnalysis.model_validate(parsed)
            else:
                result = ContentAnalysis.model_validate(parsed)
        except ValidationError as exc:
            first_error = exc.errors(include_url=False)[0]
            location = ".".join(str(part) for part in first_error["loc"])
            return None, f"invalid field {location or '<root>'}: {first_error['type']}"
        if not edition and result.score is None:
            return None, "score is required by the analysis contract"
        return result, ""
