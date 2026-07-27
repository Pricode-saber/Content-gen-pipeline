from langchain_core.prompts import PromptTemplate
from config import llm

seo_prompt = PromptTemplate.from_template("""
Optimize this content.

Conversation History:
{context}

Current Request:
Add SEO Title, Meta Description, Keywords, Slug. Improve headings.

Target Audience:
{audience}

Content:

{content}
""")

seo_chain = seo_prompt | llm


def optimize(content, context="", audience="general"):

    response = seo_chain.invoke({

        "content": content,
        "context": context,
        "audience": audience

    })

    return response.content
