"""
AI Text Summarizer — Mini Project #1

What it does:
    Takes a piece of text (from a file, or typed/pasted in) and asks Claude
    to summarize it into a few clear bullet points.

How to run it:
    python summarizer.py article.txt        # summarize a file
    python summarizer.py                     # then paste text and press Ctrl+Z, Enter (Windows)

You need an API key in your environment first (see README.md).
"""

import os
import sys

import anthropic


# ---- Settings you can change ----
# The Claude model to use. claude-opus-4-8 is the most capable.
# If you want to save credits, swap it for the cheaper, faster "claude-haiku-4-5".
MODEL = "claude-opus-4-8"

# How many bullet points to ask for.
NUMBER_OF_BULLETS = 5


def read_input_text() -> str:
    """Get the text to summarize.

    If the user passed a filename (python summarizer.py notes.txt), read that file.
    Otherwise, read whatever they type/paste into the terminal.
    """
    if len(sys.argv) > 1:
        # sys.argv[1] is the first thing typed after the script name — the filename.
        filename = sys.argv[1]
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    else:
        print("Paste the text to summarize, then press Ctrl+Z and Enter (Windows):\n")
        # sys.stdin.read() collects everything the user types until they signal "done".
        return sys.stdin.read()


def summarize(text: str) -> str:
    """Send the text to Claude and return the summary as a string."""
    # Creating the client with no arguments makes it read your API key
    # automatically from the ANTHROPIC_API_KEY environment variable.
    client = anthropic.Anthropic()

    # The "system" prompt sets the assistant's role and rules.
    system_prompt = (
        "You are a concise summarizer. Summarize the user's text into "
        f"{NUMBER_OF_BULLETS} short, clear bullet points. Keep only the most "
        "important ideas. Do not add information that isn't in the text."
    )

    # This is the actual API call to Claude.
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,          # the most output tokens; 1024 is plenty for a summary
        system=system_prompt,
        messages=[
            {"role": "user", "content": text},
        ],
    )

    # Claude's reply comes back as a list of "content blocks".
    # We walk through them and collect the text pieces.
    summary_parts = []
    for block in response.content:
        if block.type == "text":
            summary_parts.append(block.text)

    return "".join(summary_parts)


def main() -> None:
    text = read_input_text()

    # A quick safety check: if there's no real text, don't waste an API call.
    if not text.strip():
        print("No text provided. Nothing to summarize.")
        return

    print("\nSummarizing with Claude... please wait.\n")

    try:
        summary = summarize(text)
    except anthropic.AuthenticationError:
        print("Error: your API key is missing or invalid.")
        print("Set the ANTHROPIC_API_KEY environment variable (see README.md).")
        return
    except anthropic.APIError as e:
        # Any other problem talking to the API lands here.
        print(f"Something went wrong talking to the API: {e}")
        return

    print("===== SUMMARY =====")
    print(summary)
    print("===================")


# This line means: only run main() when you execute this file directly
# (not when it's imported by another file).
if __name__ == "__main__":
    main()
