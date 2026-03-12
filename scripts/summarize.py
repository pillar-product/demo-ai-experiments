"""Document summarization with Anthropic Claude."""

import anthropic

client = anthropic.Anthropic()  # Uses ANTHROPIC_API_KEY env var

def summarize_document(text: str) -> str:
    """Summarize a long document using Claude."""
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2048,
        system="You are an expert document summarizer. Extract key points, decisions, and action items. Be concise but thorough.",
        messages=[
            {"role": "user", "content": f"Please summarize the following document:\n\n{text}"}
        ]
    )
    return message.content[0].text


def summarize_meeting_notes(notes: str) -> str:
    """Summarize meeting notes with structured output."""
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system="""You are a meeting notes assistant. Extract and format:
- Key decisions made
- Action items with owners
- Open questions
- Next steps
Format as bullet points under each heading.""",
        messages=[
            {"role": "user", "content": notes}
        ]
    )
    return message.content[0].text


if __name__ == "__main__":
    sample = "This is a test document for summarization."
    print(summarize_document(sample))
