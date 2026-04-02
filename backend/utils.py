
def clean_text(transcript: str):
    cleaned = transcript.replace("\n", " ").strip()
    return cleaned