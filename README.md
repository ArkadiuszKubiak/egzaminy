# Claude Certified Developer – Exam Prep

A small Streamlit app for preparing for the **Claude Certified Developer** exams (Foundations and Professional).

## What it does

- **Module summaries.** Short study notes for each exam module, in Polish and English.
- **Exam focus.** The most important and most-tested topics in each module.
- **Quiz.** A bank of exam-style questions (400 Foundations, 238 Professional). They use scenario stems, four options (A–D) or five for "select two" (A–E), and explanations for every option, plus a Polish translation and a glossary of key terms.
- **Mock exam.** A timed simulation in the exam format (Foundations: 53 questions; Professional: 70 questions with 14 "select two"; 120 minutes each), with question navigation, flag-for-review, a review screen and results per domain.
- **Optional AI mode.** If an Anthropic API key is set, the app can generate new questions and explanations with Claude.

## Project structure

```
app.py               Streamlit app
claude_service.py    Optional Claude API calls
modules/, data/      Foundations content (modules, summaries, exam focus, question bank)
ebook/               Foundations study e-book (Polish) and audiobook scripts
professional/        Professional content, same layout, plus data/glossary.json
professional/ebook/  Professional study e-book (Polish) and audiobook scripts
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

## E-book and audiobook (Professional, Polish)

A Polish study e-book for the Professional exam lives in `professional/ebook/`: an introduction, one chapter per exam domain (each topic explained once, followed by cases from the question bank) and an exam-day strategy. It is written as plain prose so it reads well aloud; English terms are named once and explained.

**Download the audiobook:** [Release `audiobook-v2`](https://github.com/ArkadiuszKubiak/egzaminy/releases/tag/audiobook-v2)

- `CCDV-P_audiobook_Marek_v2.m4b`: the whole book in one file (2 h 10 min) with chapter markers and a cover, for audiobook apps
- `00`–`09` `*.mp3`: one file per chapter (4–21 min), with ID3 tags

The narrator is a synthetic voice (`pl-PL-MarekNeural` via edge-tts), mastered to -18 LUFS. The audio files are not stored in git, only in the release.

To rebuild the e-book or the audiobook from the chapter sources (`professional/ebook/rozdzialy/*.md`):

```bash
cd professional/ebook
python build_ebook.py                     # EPUB, single Markdown file, plain-text files for TTS
pip install edge-tts mutagen pillow       # ffmpeg must be on PATH
python make_audiobook.py --engine edge --voice pl-PL-MarekNeural --name CCDV-P_audiobook_Marek
```

`make_audiobook.py` also supports a local GPU engine (`--engine xtts`, Coqui XTTS-v2). See `professional/ebook/README.md` for details and the pronunciation lexicon.

## E-book and audiobook (Foundations, Polish)

The Foundations e-book lives in `ebook/`: an introduction, ten chapters that follow the five course modules plus software engineering basics, and an exam-day strategy. It uses the same format and the same scripts as the Professional one:

```bash
cd ebook
python build_ebook.py
python make_audiobook.py --engine edge --voice pl-PL-MarekNeural --name CCDV-F_audiobook_Marek
```

**Download the audiobook:** [Release `audiobook-foundations-v2`](https://github.com/ArkadiuszKubiak/egzaminy/releases/tag/audiobook-foundations-v2) (2 h 13 min)

The audio files are written to `ebook/audiobook/`, which is not stored in git. See `ebook/README.md`.

This is unofficial study material. It is not affiliated with or endorsed by Anthropic.
