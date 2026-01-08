def build_image_prompt(user_input: str) -> str:
    """
    Converts a coaching request into a clear image-generation prompt.
    Start simple. Later you can make this smarter (sport, view, style, etc.).
    """
    # Basic, safe, instructional style prompt
    return (
        "Educational sports coaching illustration. "
        f"Show: {user_input}. "
        "Style: clean realistic instructional illustration, not cartoon. "
        "Focus on correct technique and safe body alignment. "
        "Minimal background, neutral lighting, high clarity. "
        "No text labels, no watermarks."
    )
