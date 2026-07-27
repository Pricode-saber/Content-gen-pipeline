import time

def stream_text(text):
    """
    Streams text word by word like ChatGPT.
    """
    for word in text.split():
        yield word + " "
        time.sleep(0.04)
