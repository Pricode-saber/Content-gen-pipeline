"""Tests for the active generator-based content pipeline."""

import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config import Config
from cost_tracker import CostTracker
from pipeline.chain import run_pipeline
from utils.helper import generate_content_hash, retry_on_failure, truncate_text


class TestContentPipeline(unittest.TestCase):
    @patch("pipeline.chain.evaluate", return_value={"overall": 95, "feedback": ""})
    @patch("pipeline.chain.optimize", return_value="Optimized content")
    @patch("pipeline.chain.improve", return_value="Improved content")
    @patch("pipeline.chain.write_content", return_value="Draft content")
    @patch("pipeline.chain.generate_outline", return_value="Test outline")
    def test_run_pipeline(self, *_mocks):
        steps = list(
            run_pipeline(
                topic="Pipeline Test",
                content_type="blog",
                tone="professional",
                length=500,
                audience="general",
                messages=[],
            )
        )

        result = steps[-1]
        self.assertEqual(result["type"], "result")
        self.assertEqual(result["outline"], "Test outline")
        self.assertEqual(result["content"], "Optimized content")
        self.assertEqual(result["score"]["overall"], 95)

    @patch("pipeline.chain.evaluate", return_value={"overall": 95, "feedback": ""})
    @patch("pipeline.chain.optimize", return_value="Optimized content")
    @patch("pipeline.chain.improve", return_value="Improved content")
    @patch("pipeline.chain.write_content", return_value="Draft content")
    @patch("pipeline.chain.generate_outline", return_value="Test outline")
    def test_legacy_sidebar_values_are_normalized(self, *_mocks):
        result = list(
            run_pipeline(
                topic="Test Topic",
                content_type="Blog",
                tone="Professional",
                length="Medium",
                audience="General",
                messages=[],
            )
        )[-1]

        self.assertEqual(result["type"], "result")
        self.assertEqual(result["content"], "Optimized content")


class TestCostTracker(unittest.TestCase):
    def test_initial_state(self):
        tracker = CostTracker()
        self.assertEqual(tracker.total_tokens, 0)
        self.assertEqual(tracker.total_cost, 0.0)

    def test_add_usage(self):
        tracker = CostTracker()
        tracker.add_usage(100, 200)
        self.assertEqual(tracker.total_tokens, 300)
        self.assertGreater(tracker.total_cost, 0)


class TestHelperFunctions(unittest.TestCase):
    def test_truncate_text(self):
        text = "This is a long piece of text that should be truncated"
        truncated = truncate_text(text, max_length=20)
        self.assertLessEqual(len(truncated), 20)
        self.assertTrue(truncated.endswith("..."))

    def test_generate_content_hash(self):
        self.assertEqual(generate_content_hash("same"), generate_content_hash("same"))
        self.assertNotEqual(generate_content_hash("same"), generate_content_hash("different"))

    def test_retry_decorator(self):
        attempts = 0

        @retry_on_failure(max_attempts=3, delay=0)
        def succeeds_on_second_attempt():
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                raise ValueError("temporary failure")
            return "success"

        self.assertEqual(succeeds_on_second_attempt(), "success")
        self.assertEqual(attempts, 2)

    def test_config_attributes(self):
        self.assertTrue({"blog", "email", "social", "report"}.issubset(Config.CONTENT_TYPES))
        self.assertIsInstance(Config.GEMINI_TEMPERATURE, float)
        self.assertIsInstance(Config.MIN_QUALITY_SCORE, int)


if __name__ == "__main__":
    unittest.main()
