def estimate_tokens(text):
    return max(1, len(text.split()) * 1.3)

