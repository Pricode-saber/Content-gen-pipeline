from pipeline.outline import generate_outline
from pipeline.writer import write_content
from pipeline.grammar import improve
from pipeline.seo import optimize
from pipeline.evaluator import evaluate
from pipeline.refiner import refine
from cost_tracker import CostTracker
from utils.token_counter import estimate_tokens
from utils.context import build_context
from config import Config


def run_pipeline(topic, content_type, tone, length, audience="general", messages=None):

    content_type = str(content_type).strip().lower()
    tone = str(tone).strip().lower()
    audience = str(audience).strip().lower()

    length_presets = {"short": 500, "medium": 1000, "long": 1500}
    if isinstance(length, str):
        length = length_presets.get(length.strip().lower(), 500)
    else:
        length = int(length)

    if content_type not in {"blog", "email", "social", "report"}:
        raise ValueError(f"Unsupported content type: {content_type}")

    tracker = CostTracker()

    # Build conversation context from message history
    context = build_context(messages)

    # Step 1: Outline — progress=10
    yield {
        "type": "status",
        "message": "🧠 Understanding your request...",
        "progress": 10
    }

    outline = generate_outline(topic, content_type, context, audience)
    tracker.add_usage(estimate_tokens(topic), estimate_tokens(outline))

    yield {
        "type": "status",
        "message": "📝 Outline generated!",
        "progress": 25
    }

    # Step 2: Write — progress=45
    article = write_content(
        outline,
        content_type,
        tone,
        length,
        context,
        audience
    )
    tracker.add_usage(estimate_tokens(outline), estimate_tokens(article))

    yield {
        "type": "status",
        "message": "✍️ Article written!",
        "progress": 45
    }

    # Step 3: Grammar — progress=60
    improved = improve(article, context, audience)
    tracker.add_usage(estimate_tokens(article), estimate_tokens(improved))

    yield {
        "type": "status",
        "message": "📚 Grammar improved!",
        "progress": 60
    }

    # Step 4: SEO — progress=75
    content = optimize(improved, context, audience)
    tracker.add_usage(estimate_tokens(improved), estimate_tokens(content))

    yield {
        "type": "status",
        "message": "🔍 SEO optimization completed!",
        "progress": 75
    }

    # ---- Refinement Loop ----
    max_attempts = 1
    attempt = 1
    score = None

    while attempt <= max_attempts:

        progress_eval = 82 + (attempt - 1) * 8  # 82, 90, 98
        yield {
            "type": "status",
            "message": f"📊 Evaluating Content (Attempt {attempt})...",
            "progress": progress_eval
        }

        score = evaluate(content, context)
        tracker.add_usage(estimate_tokens(content), estimate_tokens(str(score)))

        if score["overall"] >= Config.MIN_QUALITY_SCORE:
            yield {
                "type": "status",
                "message": "✅ Quality target achieved!",
                "progress": 100
            }
            break

        yield {
            "type": "status",
            "message": "🔄 Refining Content...",
            "progress": progress_eval + 4
        }

        content = refine(
            content,
            score["feedback"],
            context,
            audience
        )
        tracker.add_usage(estimate_tokens(content), estimate_tokens(content))

        attempt += 1

    yield {
        "type": "result",
        "outline": outline,
        "content": content,
        "score": score,
        "tracker": tracker,
        "progress": 100
    }
