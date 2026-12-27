# AskMyAI

AskMyAI is a local Python command-line application that turns any topic into a structured, interactive learning session using **Ollama** and the `qwen2.5:1.5b` model.

## Features
- **Adaptive Explanations:** Explains topics at Beginner, Intermediate, or Advanced difficulty levels.
- **Everyday Examples:** Relates complex ideas to simple, real-world analogies.
- **Active Recall Quiz:** Generates 5 four-option MCQs with an answer key.
- **Concise Summary:** Wraps up each topic with a 2-3 sentence takeaway.
- **Temperature Control & Streaming:** Streams responses line-by-line via Ollama's local API (`http://127.0.0.1:11434/api/chat`).

## Prerequisites
- Python 3.x
- [Ollama](https://ollama.com/) installed locally
- `qwen2.5:1.5b` model pulled:
  ```bash
  ollama pull qwen2.5:1.5b
How to Run
Make sure Ollama is running in the background.

Run the script:

Bash
python topic_explainer.py
Enter a topic, pick your difficulty level, and type exit when done.

Roadmap
Add multi-language support (Hindi and Hinglish) using larger local models.


