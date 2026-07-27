"""
Content-Type specific writing prompts for the content generation pipeline.
Each content type has a specialised prompt tuned for its format and audience.
"""

from prompts.blog import BLOG_SYSTEM_PROMPT
from prompts.email import EMAIL_SYSTEM_PROMPT
from prompts.social import SOCIAL_SYSTEM_PROMPT
from prompts.report import REPORT_SYSTEM_PROMPT

WRITER_PROMPTS = {
    "blog": BLOG_SYSTEM_PROMPT + """

Conversation History:
{context}

Current Request:
Write a blog using this outline.

Outline:
{outline}

Tone: {tone}
Target Length: {length} words
Target Audience: {audience}

Write the complete blog in markdown format with proper headings, paragraphs, and a compelling conclusion.
""",
    "email": EMAIL_SYSTEM_PROMPT + """

Conversation History:
{context}

Current Request:
Write an email using this outline.

Outline:
{outline}

Tone: {tone}
Target Length: {length} words
Target Audience: {audience}

Write the complete email with subject line, greeting, body, and sign-off.
""",
    "social": SOCIAL_SYSTEM_PROMPT + """

Conversation History:
{context}

Current Request:
Write a social media post using this outline.

Outline:
{outline}

Tone: {tone}
Target Length: {length} words
Target Audience: {audience}

Write the complete social media post with appropriate hashtags and platform-optimized formatting.
""",
    "report": REPORT_SYSTEM_PROMPT + """

Conversation History:
{context}

Current Request:
Write a report using this outline.

Outline:
{outline}

Tone: {tone}
Target Length: {length} words
Target Audience: {audience}

Write the complete report in markdown format with executive summary, findings, analysis, recommendations, and conclusion.
"""
}
