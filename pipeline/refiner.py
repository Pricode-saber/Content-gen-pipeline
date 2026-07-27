from langchain_core.prompts import PromptTemplate
from config import llm

refine_prompt = PromptTemplate.from_template("""
You are an expert editor.

Conversation History:
{context}

Current Request:
The following content needs improvement.

Current Content:

{content}

Quality Evaluation:

{evaluation}

Target Audience:
{audience}

Improve the content by:

- Fixing grammar
- Improving readability
- Increasing engagement
- Making transitions smoother
- Improving SEO naturally
- Removing repetition

Return ONLY the improved content.
""")

refine_chain = refine_prompt | llm


def refine(content, evaluation, context="", audience="general"):

    response = refine_chain.invoke({

        "content": content,
        "evaluation": evaluation,
        "context": context,
        "audience": audience

    })

    return response.content
