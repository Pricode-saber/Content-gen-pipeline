from langchain_core.prompts import PromptTemplate
from config import llm
from prompts.router import WRITER_PROMPTS


def write_content(outline, content_type, tone, length, context="", audience="general"):

    template = WRITER_PROMPTS[content_type]

    # Append formatting requirements to the writer prompt
    formatted_template = template + """

Formatting Requirements:
- Write in proper paragraph format.
- Each paragraph should contain 3-5 sentences.
- Leave one blank line between paragraphs.
- Use Markdown headings.
- Use bullet points where appropriate.
- Never write everything in a single paragraph.
- Make the content easy to read.
"""

    prompt = PromptTemplate.from_template(formatted_template)

    chain = prompt | llm

    response = chain.invoke({
        "outline": outline,
        "tone": tone,
        "length": length,
        "context": context,
        "audience": audience
    })

    return response.content
