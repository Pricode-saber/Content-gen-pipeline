def build_context(messages, max_messages=6):
    """
    Build conversation context string from recent messages.

    Args:
        messages: List of {"role": ..., "content": ...} dicts
        max_messages: Number of most recent messages to include

    Returns:
        Formatted context string for prompt injection
    """
    if not messages:
        return ""

    context = ""
    history = messages[-max_messages:]

    for msg in history:
        role = msg["role"].capitalize()
        content = msg["content"]
        context += f"{role}: {content}\n"

    return context
