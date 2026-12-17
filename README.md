# Claude Certified Developer – Exam Prep

A small Streamlit app for preparing for the **Claude Certified Developer** exams (Foundations and Professional).

## What it does

- **Module summaries.** Short study notes for each exam module, in Polish and English.
- **Exam focus.** The most important and most-tested topics in each module.
- **Quiz.** A bank of exam-style questions. They use scenario stems, four options (A–D) or five for "select two" (A–E), and explanations for every option. Professional questions also include a Polish translation and a glossary of key terms.
- **Optional AI mode.** If an Anthropic API key is set, the app can generate new questions and explanations with Claude.

## Project structure

```
app.py               Streamlit app
claude_service.py    Optional Claude API calls
modules/, data/      Foundations content (modules, summaries, exam focus, question bank)
professional/        Professional content, same layout, plus data/glossary.json
```

## Running it

Requires Python 3.10+.

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 and choose the exam and module in the sidebar.

To turn on the optional AI features, set your API key before starting the app:

```bash
export ANTHROPIC_API_KEY=your-key        # macOS / Linux
$env:ANTHROPIC_API_KEY="your-key"        # Windows PowerShell
```

The question bank and summaries work without a key.
