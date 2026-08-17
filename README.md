# Campus Copilot

A working, fully local replica of the AI Student Support Assistant.

## What changed from the original

- **UI**: new name/branding ("Campus Copilot"), custom minimal CSS, avatars
  for user/assistant, a sidebar with topic badges, quick-question shortcuts,
  a message counter, and a "clear conversation" button.
- **Backend (`rag.py`)**: the original imported a `generate_answer` that
  didn't exist anywhere, so the app couldn't run. This version implements a
  real, self-contained retrieval pipeline — TF-IDF + cosine similarity over
  a hand-written knowledge base (`knowledge_base.py`) covering academic
  rules, attendance, examinations, scholarships, and student services.
  Answers are composed extractively from the top-matching chunks, with
  sources cited exactly like the original UI expected.
- No API keys, no network calls, no local LLM server required — it runs
  anywhere `pip install -r requirements.txt` works.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Swapping in a real LLM later

`generate_answer(question)` in `rag.py` is the only function `app.py`
depends on, and it returns `(answer: str, retrieved: list[dict])`. To wire
in Ollama or the Claude API instead of the extractive summarizer, replace
`_compose_answer` with a call to your model, passing it the `retrieved`
chunks as context — the rest of the app doesn't need to change.
