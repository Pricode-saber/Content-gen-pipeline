from langchain_core.prompts import PromptTemplate
from config import llm

grammar_prompt = PromptTemplate.from_template("""
Improve the following content.

Conversation History:
{context}

Current Request:
Fix grammar, readability, sentence flow, and formatting.

Target Audience:
{audience}

Content:

{content}

Formatting Rules:
- Preserve headings.
- Preserve bullet points.
- Preserve blank lines between paragraphs.
- Split long paragraphs into shorter ones.
- Each paragraph should be 3-5 sentences.
- Do not merge paragraphs together.
- Keep the original meaning and style intact.

Return only the improved version.
""")

grammar_chain = grammar_prompt | llm


def improve(content, context="", audience="general"):

    response = grammar_chain.invoke({

        "content": content,
        "context": context,
        "audience": audience

    })

    return response.content
