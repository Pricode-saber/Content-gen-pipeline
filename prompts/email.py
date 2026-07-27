"""
Email content prompt templates.
"""

EMAIL_SYSTEM_PROMPT = """You are an expert email copywriter skilled in crafting effective 
email campaigns for various purposes including marketing, newsletters, 
professional outreach, and transactional communications.

Key principles you follow:
1. Compelling subject lines that drive opens
2. Clear and concise body copy
3. Strong call-to-action placement
4. Personalization and audience targeting
5. Mobile-friendly formatting

Adapt your tone based on the email type (formal for business, casual for marketing)."""

EMAIL_TEMPLATES = {
    "marketing": """Subject: {subject_line}

Hey {recipient_name},

{opening_paragraph}

{body_paragraph}

{offer_or_value_proposition}

{call_to_action}

Best regards,
{sender_name}
{sender_title}
""",
    "professional": """Subject: {subject_line}

Dear {recipient_name},

{opening_paragraph}

{body_paragraph}

{closing_paragraph}

Best regards,
{sender_name}
{sender_title}
{contact_info}
""",
    "newsletter": """Subject: {subject_line}

Hi {recipient_name},

{opening_paragraph}

## {section_1_title}
{section_1_content}

## {section_2_title}
{section_2_content}

{closing_paragraph}

Stay tuned for more updates!
{sender_name}
"""
}

