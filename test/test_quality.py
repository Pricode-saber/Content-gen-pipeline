"""
Unit tests for the Quality Evaluator module.
Tests content quality scoring across different content types and metrics.
"""

import os
import sys
import unittest

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from evaluator import QualityEvaluator


class TestQualityEvaluator(unittest.TestCase):
    """Test cases for the QualityEvaluator class."""

    def setUp(self):
        """Set up test fixtures."""
        self.evaluator = QualityEvaluator()

    def test_empty_content(self):
        """Test evaluation of empty content."""
        score = self.evaluator.evaluate("", "blog")
        self.assertEqual(score, 0.0)

    def test_perfect_length_blog(self):
        """Test blog content with ideal length."""
        # Create content with ~800 words (within ideal blog range)
        content = " ".join(["word"] * 800)
        score = self.evaluator._evaluate_length(content, "blog")
        self.assertEqual(score, 1.0)

    def test_too_short_content(self):
        """Test very short content."""
        content = "Short content."
        score = self.evaluator.evaluate(content, "blog")
        # Should get a low score but not zero
        self.assertLess(score, 0.5)

    def test_good_structure(self):
        """Test content with good structure."""
        content = """# Introduction

This is the first paragraph. It introduces the topic.

## Main Section

This is the second paragraph with more detail. It covers important points.

- Bullet point one
- Bullet point two
- Bullet point three

## Conclusion

This is the conclusion paragraph. It wraps everything up nicely."""

        score = self.evaluator._evaluate_structure(content, "blog")
        self.assertGreater(score, 0.7)

    def test_poor_structure(self):
        """Test content with poor structure (single block)."""
        content = "This is just one long block of text without any paragraph breaks or structure. It just keeps going on and on without any formatting. This makes it hard to read and poorly structured."
        score = self.evaluator._evaluate_structure(content, "blog")
        self.assertLess(score, 0.5)

    def test_readability_good(self):
        """Test content with good readability."""
        content = "This is a well-written sentence. It has good length. The words are clear. Each sentence is easy to read. The reader will understand it well."
        score = self.evaluator._evaluate_readability(content, "blog")
        self.assertGreater(score, 0.7)

    def test_keyword_diversity(self):
        """Test content with good keyword diversity."""
        # More unique words
        content = "The quick brown fox jumps over the lazy dog near the riverbank"
        diversity_score = self.evaluator._evaluate_keyword_density(content, "blog")
        self.assertGreater(diversity_score, 0.5)

    def test_originality_with_transitions(self):
        """Test content with transition words and engaging elements."""
        content = """However, the results were surprising. Therefore, we need to reconsider our approach. 
Furthermore, the data shows a 45% improvement. What does this mean for us? "Innovation drives growth" 
as the CEO stated. Additionally, customer feedback was positive."""

        score = self.evaluator._evaluate_originality(content, "blog")
        self.assertGreater(score, 0.7)

    def test_content_type_email(self):
        """Test evaluation for email content type."""
        content = """Subject: Monthly Newsletter

Dear valued customer,

We are excited to share our latest updates with you.

Best regards,
The Team"""
        score = self.evaluator.evaluate(content, "email")
        # Should get a reasonable score
        self.assertGreater(score, 0.3)

    def test_content_type_social(self):
        """Test evaluation for social media content type."""
        content = "Excited to announce our new product launch! #innovation #tech #launch"
        score = self.evaluator.evaluate(content, "social")
        self.assertGreater(score, 0.3)

    def test_content_type_report(self):
        """Test evaluation for report content type."""
        content = """# Annual Report 2024

## Executive Summary
This report covers our performance.

## Findings
Revenue grew by 25% this year.

## Recommendations
We recommend expanding into new markets."""
        score = self.evaluator.evaluate(content, "report")
        self.assertGreater(score, 0.3)

    def test_detailed_scoring(self):
        """Test detailed scoring breakdown."""
        content = "This is a test content with multiple sentences. It has structure and variety."

        detailed = self.evaluator.get_detailed_score(content, "blog")
        self.assertIn("length", detailed)
        self.assertIn("readability", detailed)
        self.assertIn("structure", detailed)
        self.assertIn("keyword_density", detailed)
        self.assertIn("originality_indicators", detailed)
        self.assertIn("overall", detailed)

        # Overall should be equal to evaluate() result
        overall = self.evaluator.evaluate(content, "blog")
        self.assertEqual(detailed["overall"], overall)

    def test_high_quality_content(self):
        """Test content that should score highly across all metrics."""
        content = """# The Future of Artificial Intelligence

## Introduction
Artificial Intelligence is transforming industries at an unprecedented pace. 
This article explores the key trends shaping the future of AI technology.

## Current Landscape
The AI industry has grown by 45% in the last year alone. However, challenges remain. 
Furthermore, new breakthroughs are emerging regularly. What does this mean for businesses?

## Key Trends
- Machine learning adoption is accelerating
- Natural language processing is becoming more sophisticated
- Computer vision applications are expanding rapidly

## Conclusion
The future of AI looks promising. Therefore, organizations should invest in AI capabilities now. 
As industry experts note, "AI is not just a technology trend—it's a fundamental shift."

---

*Generated by Content Generation Pipeline*"""

        score = self.evaluator.evaluate(content, "blog")
        self.assertGreater(score, 0.6)

    def test_identical_content_same_score(self):
        """Test that identical content gets the same score."""
        content = "Test content for consistency checking. This should produce the same score."
        score1 = self.evaluator.evaluate(content, "blog")
        score2 = self.evaluator.evaluate(content, "blog")
        self.assertEqual(score1, score2)

    def test_mathematical_expressions(self):
        """Test content with mathematical expressions."""
        content = "The ROI increased by 45.67% compared to last quarter."
        score = self.evaluator._evaluate_originality(content, "report")
        self.assertGreater(score, 0.5)


if __name__ == "__main__":
    unittest.main()

