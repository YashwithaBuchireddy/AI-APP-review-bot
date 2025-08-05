def generate_reply_prompt(review_text: str, tone: str) -> str:
    tone_instructions = {
        "friendly": "Reply in a friendly and warm tone.",
        "professional": "Reply in a concise, professional, and respectful manner.",
        "empathetic": "Reply with empathy and understanding."
    }

    tone_instruction = tone_instructions.get(tone.lower(), "Reply appropriately.")

    return f"""
    Review: "{review_text}"
    {tone_instruction}
    Compose a suitable response.
    """
