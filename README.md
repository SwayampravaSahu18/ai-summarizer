# AI Text Summarizer

A simple command-line tool that summarizes any text into a few clear bullet
points using Claude (Anthropic's AI). My first end-to-end AI project.

## What it does

You give it text — a file or something you paste in — and it returns a short
summary. Under the hood it calls the Claude API.

## Tech used

- Python
- The official `anthropic` Python SDK
- Claude (`claude-opus-4-8`)

## Setup

1. **Install the requirement:**
   ```
   pip install -r requirements.txt
   ```

2. **Add your API key** (get it from the Anthropic Console or your Euron credits).
   On Windows PowerShell:
   ```
   $env:ANTHROPIC_API_KEY = "sk-ant-your-key-here"
   ```
   (To set it permanently, search Windows for "environment variables".)

## Usage

Summarize a file:
```
python summarizer.py sample.txt
```

Or paste text directly:
```
python summarizer.py
```
then paste your text and press `Ctrl+Z` then `Enter`.

## What I learned

- How to call an AI model from Python using an official SDK
- How to read an API key safely from an environment variable (never hard-code it)
- How to use a system prompt to control the AI's behavior
- How to read the API response and handle errors
