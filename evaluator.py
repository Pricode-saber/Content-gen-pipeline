"""
Quality Evaluator for generated content.
Assesses content quality based on multiple metrics.
"""

import re
from typing import Dict, Any, Optional
from config import Config
from utils.logger import setup_logger

logger = setup_logger(__name__)


class QualityEvaluator:
    """Evaluates the quality of generated content."""

    def __init__(self):
        """Initialize the quality evaluator with metrics configuration."""
        self.metrics = {
            "length": self._evaluate_length,
            "readability": self._evaluate_readability,
            "structure": self._evaluate_structure,
            "keyword_density": self._evaluate_keyword_density,
            "originality_indicators": self._evaluate_originality
        }

    def evaluate(
        self,
        content: str,
        content_type: str,
        topic: Optional[str] = None
    ) -> float:
        """
        Evaluate the overall quality of content.

        Args:
            content: The generated content to evaluate
            content_type: Type of content (blog, email, social, report)
            topic: Original topic for relevance checking

        Returns:
            Quality score between 0.0 and 1.0
        """
        logger.debug(f"Evaluating {content_type} content quality")

        scores = {}
        for metric_name, metric_func in self.metrics.items():
            try:
                score = metric_func(content, content_type)
                scores[metric_name] = score
                logger.debug(f"  {metric_name}: {score:.2f}")
            except Exception as e:
                logger.warning(f"Metric '{metric_name}' failed: {e}")
                scores[metric_name] = 0.5

        # Calculate weighted average
        weights = {
            "length": 0.15,
            "readability": 0.25,
            "structure": 0.25,
            "keyword_density": 0.15,
            "originality_indicators": 0.20
        }

        final_score = sum(
            scores.get(metric, 0.5) * weight
            for metric, weight in weights.items()
        )

        logger.info(f"Overall quality score: {final_score:.2f}")
        return round(final_score, 2)

    def _evaluate_length(self, content: str, content_type: str) -> float:
        """
        Evaluate if content length is appropriate for the type.

        Returns:
            Score based on length appropriateness (0.0 - 1.0)
        """
        word_count = len(content.split())
        char_count = len(content)

        # Expected word ranges for different content types
        length_ranges = {
            "blog": (300, 2000),
            "email": (50, 500),
            "social": (20, 300),
            "report": (500, 5000)
        }

        min_words, max_words = length_ranges.get(content_type, (100, 1000))

        if word_count < min_words:
            score = word_count / min_words
        elif word_count > max_words:
            score = max_words / word_count
        else:
            score = 1.0

        return max(0.0, min(1.0, score))

    def _evaluate_readability(self, content: str, content_type: str) -> float:
        """
        Evaluate readability based on sentence length and complexity.

        Returns:
            Readability score (0.0 - 1.0)
        """
        if not content.strip():
            return 0.0

        sentences = re.split(r'[.!?]+', content)
        sentences = [s.strip() for s in sentences if s.strip()]

        if not sentences:
            return 0.0

        # Average sentence length in words
        avg_words_per_sentence = sum(len(s.split()) for s in sentences) / len(sentences)

        # Ideal average sentence length: 15-20 words
        if avg_words_per_sentence < 5:
            score = avg_words_per_sentence / 5
        elif avg_words_per_sentence <= 20:
            score = 1.0
        elif avg_words_per_sentence <= 30:
            score = 1.0 - (avg_words_per_sentence - 20) / 10
        else:
            score = 0.3

        return max(0.0, min(1.0, score))

    def _evaluate_structure(self, content: str, content_type: str) -> float:
        """
        Evaluate content structure (paragraphs, headings, formatting).

        Returns:
            Structure score (0.0 - 1.0)
        """
        if not content.strip():
            return 0.0

        score = 0.5  # Base score

        # Check for paragraph breaks
        paragraphs = content.split('\n\n')
        if len(paragraphs) >= 2:
            score += 0.2

        # Check for proper sentence capitalization
        capital_sentences = len(re.findall(r'[A-Z][^.!?]*[.!?]', content))
        total_sentences = len(re.split(r'[.!?]+', content))
        if total_sentences > 0:
            cap_ratio = capital_sentences / total_sentences
            if cap_ratio > 0.8:
                score += 0.15

        # Check for bullet points or lists (good for structure)
        if re.search(r'[-*]\s', content):
            score += 0.15

        # Penalize if content is a single block
        if '\n' not in content.strip():
            score -= 0.3

        return max(0.0, min(1.0, score))

    def _evaluate_keyword_density(self, content: str, content_type: str) -> float:
        """
        Evaluate keyword density - check for variety in vocabulary.

        Returns:
            Keyword density score (0.0 - 1.0)
        """
        if not content.strip():
            return 0.0

        words = content.lower().split()
        unique_words = set(words)

        if len(words) < 10:
            return 0.5

        # Ratio of unique to total words
        uniqueness_ratio = len(unique_words) / len(words)

        # Ideal uniqueness ratio: 0.4 - 0.7
        if uniqueness_ratio < 0.2:
            score = uniqueness_ratio / 0.2
        elif uniqueness_ratio <= 0.7:
            score = 1.0
        else:
            score = 0.7 / uniqueness_ratio

        return max(0.0, min(1.0, score))

    def _evaluate_originality(self, content: str, content_type: str) -> float:
        """
        Evaluate indicators of originality and quality writing.

        Returns:
            Originality score (0.0 - 1.0)
        """
        if not content.strip():
            return 0.0

        score = 0.5
        content_lower = content.lower()

        # Positive indicators (transition words, varied sentence starts)
        transition_words = [
            'however', 'therefore', 'furthermore', 'moreover',
            'consequently', 'additionally', 'meanwhile', 'nevertheless'
        ]
        transition_count = sum(
            1 for word in transition_words if word in content_lower
        )
        score += min(0.2, transition_count * 0.05)

        # Check for data/statistics references
        if re.search(r'\d+%|\d+ percent|\d+\.\d+', content):
            score += 0.1

        # Check for questions or engaging elements
        if '?' in content:
            score += 0.1

        # Check for quotes or cited material
        if '"' in content or "'" in content:
            score += 0.1

        return max(0.0, min(1.0, score))

    def get_detailed_score(self, content: str, content_type: str) -> Dict[str, Any]:
        """
        Get detailed breakdown of quality metrics.

        Args:
            content: Content to evaluate
            content_type: Type of content

        Returns:
            Dictionary with individual metric scores
        """
        detailed = {}
        for metric_name, metric_func in self.metrics.items():
            try:
                detailed[metric_name] = metric_func(content, content_type)
            except Exception as e:
                detailed[metric_name] = 0.5
                logger.warning(f"Metric '{metric_name}' failed: {e}")

        detailed["overall"] = self.evaluate(content, content_type)
        return detailed

