"""
Content Generation Pipeline with 5-Step Prompt Chaining.

Pipeline Flow:
  1. Generate Outline  →  2. Expand Content  →  3. Grammar Polish  →  4. SEO Optimize  →  5. Quality Eval
"""

from typing import Dict, Any, Optional
from langchain_core.prompts import PromptTemplate
from config import llm
from evaluator import QualityEvaluator
from cost_tracker import CostTracker
from utils.helper import save_content
from utils.logger import setup_logger

logger = setup_logger(__name__)

# ============================================================
# PROMPT 1 — Generate Outline
# ============================================================
OUTLINE_PROMPT = PromptTemplate.from_template("""
You are a professional content strategist.

Generate a detailed outline for a {content_type} on the topic:

Topic: {topic}
Target Audience: {audience}

The outline must contain:
- A compelling title
- An introduction hook
- 5 Main Sections with sub-points
- A conclusion with call-to-action
""")

# ============================================================
# PROMPT 2 — Expand Outline into Full Content
# ============================================================
EXPAND_PROMPT = PromptTemplate.from_template("""
You are a professional writer specializing in {content_type} content.

Write a complete, well-researched {content_type} using the outline below.

**Outline:**
{outline}

**Tone:** {tone}
**Target Length:** {length} words

Requirements:
- Write in a natural, engaging style
- Use smooth transitions between sections
- Include relevant examples or analogies
- Maintain consistent voice throughout
""")

# ============================================================
# PROMPT 3 — Grammar & Readability Polish
# ============================================================
GRAMMAR_PROMPT = PromptTemplate.from_template("""
You are a professional editor and proofreader.

Polish the following content for grammar, clarity, and readability.

**Original Content:**
{content}

Improvements needed:
- Fix any grammar, spelling, or punctuation errors
- Improve sentence flow and readability
- Break up long sentences for clarity
- Ensure consistent tense and voice
- Keep the original meaning and style intact

Return ONLY the polished version of the content.
""")

# ============================================================
# PROMPT 4 — SEO Optimization
# ============================================================
SEO_PROMPT = PromptTemplate.from_template("""
You are an SEO content optimization expert.

Optimize the following {content_type} for search engines while keeping it natural.

**Content:**
{content}

**Target Topic:** {topic}

Optimization tasks:
- Naturally incorporate relevant keywords related to: {topic}
- Improve headings for SEO value
- Add or improve meta-description style opening
- Ensure content has good keyword density (not keyword stuffing)
- Keep the content natural and readable

Return ONLY the SEO-optimized version of the content.
""")

# ============================================================
# PROMPT 5 — Quality Evaluation Prompt (LLM-based assessment)
# ============================================================
QUALITY_PROMPT = PromptTemplate.from_template("""
You are a content quality assessor.

Evaluate the following {content_type} content on a scale of 0.0 to 1.0 for each metric:

**Content:**
{content}

**Topic:** {topic}

Metrics to score:
1. relevance_to_topic — How well does it cover the topic?
2. grammar_and_clarity — Is it grammatically correct and clear?
3. seo_friendliness — Is it well-optimized for search?
4. readability — Is it easy to read and well-structured?
5. engagement — Does it hook and retain the reader?

Return ONLY a JSON object in this exact format:
{{
  "relevance_to_topic": 0.0,
  "grammar_and_clarity": 0.0,
  "seo_friendliness": 0.0,
  "readability": 0.0,
  "engagement": 0.0,
  "overall_score": 0.0
}}
""")

# ============================================================
# PIPELINE CLASS
# ============================================================

class ContentPipeline:
    """Orchestrates the 5-step content generation chain."""

    CHAIN_STEPS = [
        "1️⃣ Generating Outline...",
        "2️⃣ Expanding Content...",
        "3️⃣ Polishing Grammar & Readability...",
        "4️⃣ Optimizing for SEO...",
        "5️⃣ Evaluating Quality...",
    ]

    def __init__(
        self,
        enable_quality_check: bool = True,
        enable_cost_tracking: bool = True,
        output_dir: str = "outputs",
    ):
        self.enable_quality_check = enable_quality_check
        self.enable_cost_tracking = enable_cost_tracking
        self.output_dir = output_dir
        self.evaluator = QualityEvaluator() if enable_quality_check else None
        self.cost_tracker = CostTracker() if enable_cost_tracking else None
        self.step_outputs: Dict[str, Any] = {}
        logger.info("ContentPipeline initialized")

    def run(
        self,
        topic: str,
        content_type: str,
        tone: str = "professional",
        length: int = 800,
        audience: str = "general",
    ) -> Dict[str, Any]:
        """
        Execute the full 5-step content generation pipeline.

        Args:
            topic: Content topic/subject
            content_type: Type (blog, email, social, report)
            tone: Writing tone
            length: Target word count
            audience: Target audience

        Returns:
            Dict with all pipeline outputs
        """
        logger.info(f"Starting pipeline: topic='{topic}', type='{content_type}', tone='{tone}', length={length}")

        # ---------- Step 1: Outline ----------
        logger.info("Step 1: Generating outline...")
        outline_chain = OUTLINE_PROMPT | llm
        outline = outline_chain.invoke({
            "topic": topic,
            "content_type": content_type,
            "audience": audience
        }).content
        self.step_outputs["outline"] = outline
        self._track_usage("outline_generation")

        # ---------- Step 2: Expand ----------
        logger.info("Step 2: Expanding content...")
        expand_chain = EXPAND_PROMPT | llm
        expanded = expand_chain.invoke({
            "content_type": content_type,
            "outline": outline,
            "tone": tone,
            "length": length
        }).content
        self.step_outputs["expanded"] = expanded
        self._track_usage("content_expansion")

        # ---------- Step 3: Grammar Polish ----------
        logger.info("Step 3: Polishing grammar...")
        grammar_chain = GRAMMAR_PROMPT | llm
        polished = grammar_chain.invoke({"content": expanded}).content
        self.step_outputs["polished"] = polished
        self._track_usage("grammar_polish")

        # ---------- Step 4: SEO Optimize ----------
        logger.info("Step 4: Optimizing SEO...")
        seo_chain = SEO_PROMPT | llm
        seo_optimized = seo_chain.invoke({
            "content": polished,
            "topic": topic,
            "content_type": content_type
        }).content
        self.step_outputs["seo_optimized"] = seo_optimized
        self._track_usage("seo_optimization")

        # ---------- Step 5: Quality Evaluation ----------
        logger.info("Step 5: Evaluating quality...")

        # LLM-based quality assessment
        quality_chain = QUALITY_PROMPT | llm
        llm_eval_raw = quality_chain.invoke({
            "content": seo_optimized,
            "topic": topic,
            "content_type": content_type
        }).content
        self.step_outputs["llm_evaluation_raw"] = llm_eval_raw
        self._track_usage("quality_evaluation")

        # Parse LLM quality evaluation JSON
        import json
        import re
        try:
            json_match = re.search(r'\{.*\}', llm_eval_raw, re.DOTALL)
            if json_match:
                llm_quality = json.loads(json_match.group())
            else:
                llm_quality = {"overall_score": 0.5, "error": "parse_failed"}
        except (json.JSONDecodeError, AttributeError):
            llm_quality = {"overall_score": 0.5, "error": "parse_failed"}

        self.step_outputs["llm_quality"] = llm_quality

        # Programmatic quality evaluation
        programmatic_score = None
        if self.evaluator:
            programmatic_score = self.evaluator.evaluate(seo_optimized, content_type, topic)
            self.step_outputs["programmatic_quality_score"] = programmatic_score

        # ---------- Final Output ----------
        final_content = seo_optimized

        # Save to disk
        output_path = save_content(
            content=final_content,
            content_type=content_type,
            topic=topic,
            output_dir=self.output_dir,
            metadata={
                "tone": tone,
                "length": length,
                "audience": audience,
                "llm_quality": llm_quality,
                "programmatic_quality": programmatic_score,
            }
        )

        # Cost summary
        cost_summary = None
        if self.cost_tracker:
            cost_summary = self.cost_tracker.get_cost_summary()

        result = {
            "topic": topic,
            "content_type": content_type,
            "tone": tone,
            "length": length,
            "outline": outline,
            "content": final_content,
            "llm_quality": llm_quality,
            "programmatic_quality": programmatic_score,
            "output_path": output_path,
            "cost_summary": cost_summary,
            "step_outputs": self.step_outputs,
        }

        logger.info(f"Pipeline completed. Quality score: {llm_quality.get('overall_score', 'N/A')}")
        return result

    def _track_usage(self, operation: str):
        """Track token usage for cost tracking if enabled."""
        if self.cost_tracker:
            # Estimate: roughly 4 chars per token
            estimated_tokens = 500  # conservative estimate per API call
            model = "gemini-2.5-flash"
            self.cost_tracker.add_cost(tokens=estimated_tokens, model=model, operation=operation)

