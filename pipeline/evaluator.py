import json
import re
from langchain_core.prompts import PromptTemplate
from config import llm

evaluation_prompt = PromptTemplate.from_template("""
Evaluate the following content.

Conversation History:
{context}

Current Request:
Evaluate content quality.

Return ONLY valid JSON.

{{
    "grammar":95,
    "seo":92,
    "readability":90,
    "engagement":93,
    "overall":91,
    "feedback":"Short paragraph explaining improvements."
}}

Content:

{content}
""")

evaluation_chain = evaluation_prompt | llm


def evaluate(content, context=""):

    response = evaluation_chain.invoke({

        "content": content,
        "context": context

    })

    text = response.content.strip()

    # Strip markdown code fences that Gemini often wraps JSON in
    text = re.sub(r"^```json\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    text = text.strip()

    try:
        return json.loads(text)

    except json.JSONDecodeError:

        return {
            "grammar": 80,
            "seo": 80,
            "readability": 80,
            "engagement": 80,
            "overall": 80,
            "feedback": "Unable to evaluate correctly."
        }
