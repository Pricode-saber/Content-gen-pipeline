from langchain_core.prompts import PromptTemplate
from config import llm

outline_prompt = PromptTemplate.from_template("""
You are an expert content strategist.

Conversation History:
{context}

Current Request:
{topic}

Generate a detailed outline.

Content Type:
{content_type}

Target Audience:
{audience}

Requirements:

- Catchy Title
- Introduction
- 5 Headings
- Conclusion
- FAQs
""")

outline_chain = outline_prompt | llm


def generate_outline(topic, content_type, context="", audience="general"):

    response = outline_chain.invoke({
        "topic": topic,
        "content_type": content_type,
        "context": context,
        "audience": audience
    })

    return response.content

