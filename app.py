"""Claude Certified Developer (Foundations + Professional): streszczenia modułów i quiz.

Każdy egzamin ma własny katalog główny (<root>) o tej samej strukturze:
  <root>/modules/<id>.md                   – treść modułu (źródło)
  <root>/data/summaries/<id>_pl.md|_en.md  – streszczenia z wyjaśnieniami
  <root>/data/exam_focus/<id>_pl.md|_en.md – najważniejsze tematy na egzamin
  <root>/data/questions/<id>.json          – baza pytań (pytania EN, wyjaśnienia PL + EN)

  Foundations:  <root> = katalog projektu
  Professional: <root> = professional/

Uruchomienie:  streamlit run app.py
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

import streamlit as st

from claude_service import (
    ClaudeServiceError,
    api_available,
    generate_explanation,
    generate_question,
    generate_summary,
)

BASE = Path(__file__).parent

EXAMS = {
    "foundations": {
        "label": "Foundations",
        "name": "Claude Certified Developer – Foundations",
        "root": BASE,
    },
    "professional": {
        "label": "Professional",
        "name": "Claude Certified Developer – Professional",
        "root": BASE / "professional",
    },
}

SOURCE_BANK = "📚 Baza pytań (JSON)"
SOURCE_API = "🤖 Generuj przez API"

st.set_page_config(page_title="Claude Certified Developer", page_icon="🎓", layout="wide")

exam_id = st.sidebar.segmented_control(
    "Egzamin / Exam",
    list(EXAMS),
    format_func=lambda e: EXAMS[e]["label"],
    default="foundations",
    key="exam",
) or "foundations"
EXAM = EXAMS[exam_id]
ROOT = EXAM["root"]
MODULES_DIR = ROOT / "modules"
SUMMARIES_DIR = ROOT / "data" / "summaries"
QUESTIONS_DIR = ROOT / "data" / "questions"
EXAM_FOCUS_DIR = ROOT / "data" / "exam_focus"


# ---------------------------------------------------------------- dane

@st.cache_data
def load_modules(modules_dir: Path) -> dict[str, dict]:
    modules = {}
    for path in sorted(modules_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = (text.splitlines()[0] if text else path.stem).lstrip("# ").strip()
        modules[path.stem] = {"title": title or path.stem, "content": text}
    return modules


def load_summary(module_id: str) -> dict | None:
    pl = SUMMARIES_DIR / f"{module_id}_pl.md"
    en = SUMMARIES_DIR / f"{module_id}_en.md"
    if pl.exists() and en.exists():
        return {"pl": pl.read_text(encoding="utf-8"), "en": en.read_text(encoding="utf-8")}
    return None


def save_summary(module_id: str, data: dict) -> None:
    SUMMARIES_DIR.mkdir(parents=True, exist_ok=True)
    (SUMMARIES_DIR / f"{module_id}_pl.md").write_text(data["summary_pl"], encoding="utf-8")
    (SUMMARIES_DIR / f"{module_id}_en.md").write_text(data["summary_en"], encoding="utf-8")


def load_md_pair(directory: Path, stem: str) -> dict | None:
    pl, en = directory / f"{stem}_pl.md", directory / f"{stem}_en.md"
    if pl.exists() and en.exists():
        return {"pl": pl.read_text(encoding="utf-8"), "en": en.read_text(encoding="utf-8")}
    return None


@st.cache_data
def _load_bank_file(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))["questions"]


def load_bank(module_id: str) -> list[dict]:
    return _load_bank_file(QUESTIONS_DIR / f"{module_id}.json")


@st.cache_data
def load_glossary(path: Path) -> list[dict]:
    if not path.exists():
        return []
    terms = json.loads(path.read_text(encoding="utf-8"))["terms"]
    return [{**t, "rx": re.compile(t["match"], re.IGNORECASE)} for t in terms]


def glossary_for(q: dict) -> list[dict]:
    text = " ".join([q["question"], *q["options"].values()])
    return [t for t in load_glossary(ROOT / "data" / "glossary.json") if t["rx"].search(text)]


def show_polish_help(q: dict) -> None:
    terms = glossary_for(q)
    if not q.get("question_pl") and not terms:
        return
    with st.expander("🇵🇱 Pokaż po polsku + słowniczek"):
        if q.get("question_pl"):
            st.markdown(q["question_pl"])
            for letter, text in q.get("options_pl", {}).items():
                st.markdown(f"**{letter})** {text}")
        if terms:
            st.markdown("---\n**📖 Słowniczek**")
            st.markdown("\n".join(f"- **{t['term']}** — {t['pl']}" for t in terms))


def quiz_state(module_id: str, source: str) -> dict:
    all_quiz = st.session_state.setdefault("quiz", {})
    return all_quiz.setdefault(
        f"{exam_id}|{module_id}|{source}",
        {"question": None, "chosen": None, "explanation": None, "exhausted": False,
         "topics": [], "asked": 0, "correct": 0},
    )


# ---------------------------------------------------------------- sidebar

modules = load_modules(MODULES_DIR)
if not modules:
    st.error(f"Brak plików modułów w {MODULES_DIR}")
    st.stop()

st.sidebar.title(f"🎓 Claude Developer\n{EXAM['label']}")
module_id = st.sidebar.radio(
    "Moduł / Module",
    list(modules),
    format_func=lambda m: modules[m]["title"],
    key=f"module_{exam_id}",
)
module = modules[module_id]

st.title(module["title"])


# ---------------------------------------------------------------- streszczenie

def show_summary() -> None:
    summary = load_summary(module_id)
    if api_available():
        label = "🔄 Wygeneruj ponownie (API)" if summary else "✨ Wygeneruj streszczenie (API)"
        if st.button(label):
            with st.spinner("Claude streszcza moduł (PL + EN)…"):
                try:
                    save_summary(module_id, generate_summary(module["title"], module["content"], EXAM["name"]))
                except ClaudeServiceError as e:
                    st.error(str(e))
                    return
            st.rerun()
    if summary is None:
        st.info(f"Brak streszczenia w {SUMMARIES_DIR}.")
        return
    tab_pl, tab_en = st.tabs(["🇵🇱 Polski", "🇬🇧 English"])
    with tab_pl:
        st.markdown(summary["pl"])
    with tab_en:
        st.markdown(summary["en"])


# ---------------------------------------------------------------- na egzamin

def show_exam_focus() -> None:
    focus = load_md_pair(EXAM_FOCUS_DIR, module_id)
    overview = load_md_pair(EXAM_FOCUS_DIR, "_overview")
    if focus is None:
        st.info(f"Brak pliku z kluczowymi tematami w {EXAM_FOCUS_DIR}.")
        return
    tab_pl, tab_en = st.tabs(["🇵🇱 Polski", "🇬🇧 English"])
    for tab, lang, label in (
        (tab_pl, "pl", "Format egzaminu, wagi domen i strategia odpowiadania"),
        (tab_en, "en", "Exam format, domain weights and answering strategy"),
    ):
        with tab:
            st.markdown(focus[lang])
            if overview:
                with st.expander(label, icon=":material/school:"):
                    st.markdown(overview[lang])


# ---------------------------------------------------------------- quiz

DIFFICULTY_ALL = "Wszystkie / All"
DIFFICULTY_LABELS = {"standard": "Standardowe / Standard", "hard": "Trudne / Hard"}


NUMBER_WORDS = {2: "two", 3: "three"}


def is_multi(q: dict) -> bool:
    """Pytanie typu 'Select two': correct to lista liter."""
    return isinstance(q["correct"], list)


def is_correct(q: dict, chosen) -> bool:
    if is_multi(q):
        return sorted(chosen or []) == sorted(q["correct"])
    return chosen == q["correct"]


def fmt_answer(ans) -> str:
    return ", ".join(sorted(ans)) if isinstance(ans, list) else str(ans)


def seen_ids(mid: str) -> set[str]:
    """ID pytań z bazy, które padły już w tej sesji (per moduł) — nie mogą się powtórzyć."""
    return st.session_state.setdefault("seen", {}).setdefault(f"{exam_id}|{mid}", set())


def available_pool(bank: list[dict], difficulty: str) -> list[dict]:
    seen = seen_ids(module_id)
    return [
        q for q in bank
        if q["id"] not in seen
        and (difficulty == DIFFICULTY_ALL
             or DIFFICULTY_LABELS[q.get("difficulty", "standard")] == difficulty)
    ]


def next_question(qs: dict, source: str, difficulty: str) -> None:
    if source == SOURCE_BANK:
        pool = available_pool(load_bank(module_id), difficulty)
        if not pool:
            qs.update(question=None, chosen=None, explanation=None, exhausted=True)
            return
        q = random.choice(pool)
        seen_ids(module_id).add(q["id"])
    else:
        with st.spinner("Claude układa pytanie…"):
            try:
                q = generate_question(module["title"], module["content"], qs["topics"], EXAM["name"])
            except ClaudeServiceError as e:
                st.error(str(e))
                return
    qs.update(question=q, chosen=None, explanation=None, exhausted=False)
    qs["topics"].append(q["topic"])
    qs["asked"] += 1


def show_quiz() -> None:
    sources = [SOURCE_BANK] + ([SOURCE_API] if api_available() else [])
    source = st.sidebar.radio("Źródło pytań / Source", sources)
    qs = quiz_state(module_id, source)
    bank = load_bank(module_id)

    if source == SOURCE_BANK and not bank:
        st.warning(f"Brak bazy pytań: {QUESTIONS_DIR / (module_id + '.json')}")
        return

    difficulty = DIFFICULTY_ALL
    if source == SOURCE_BANK:
        difficulty = st.sidebar.segmented_control(
            "Poziom trudności / Difficulty",
            [DIFFICULTY_ALL, *DIFFICULTY_LABELS.values()],
            default=DIFFICULTY_ALL,
            key="difficulty",
        ) or DIFFICULTY_ALL
        left = len(available_pool(bank, difficulty))
        st.sidebar.caption(
            f"Pytań w bazie: {len(bank)} · wykorzystane w tej sesji: "
            f"{len(seen_ids(module_id))} · pozostało (wybrany poziom): {left}"
        )

    answered = qs["chosen"] is not None
    done = qs["asked"] - (0 if answered or not qs["question"] else 1)
    if done > 0:
        st.sidebar.metric("Wynik / Score", f"{qs['correct']} / {done}")
    if done > 0 and st.sidebar.button("↺ Reset wyniku"):
        qs.update(asked=0, correct=0, question=None, chosen=None, explanation=None)
        st.rerun()

    if qs["question"] is None:
        if qs.get("exhausted"):
            st.info(
                "Wykorzystano wszystkie pytania z tego modułu (dla wybranego poziomu) "
                "w tej sesji. Zmień poziom trudności albo wyczyść historię, aby zacząć od nowa.",
                title="Koniec puli pytań",
            )
            if st.button("Wyczyść historię pytań modułu"):
                seen_ids(module_id).clear()
                qs["exhausted"] = False
                st.rerun()
            return
        st.write("Pytania są losowane po jednym i nie powtarzają się w trakcie sesji. "
                 "Pytania i odpowiedzi są po angielsku (jak na egzaminie), wyjaśnienia po polsku i angielsku. "
                 "Pod pytaniem z bazy jest panel „🇵🇱 Pokaż po polsku + słowniczek”.")
        if st.button("▶️ Rozpocznij quiz / Start", type="primary"):
            next_question(qs, source, difficulty)
            st.rerun()
        return

    q = qs["question"]
    st.subheader(f"Question {qs['asked']}")
    level = q.get("difficulty", "standard")
    st.caption(f"Topic: {q['topic']} · {'🔥 Hard' if level == 'hard' else 'Standard'}")
    st.markdown(q["question"])
    show_polish_help(q)

    letters = list(q["options"])
    answer_key = f"answer_{exam_id}_{module_id}_{source}_{qs['asked']}"
    if is_multi(q):
        need = len(q["correct"])
        st.markdown(f"**Select {NUMBER_WORDS.get(need, need)}.** / Zaznacz {need}.")
        prev = set(qs["chosen"] or [])
        picks = [
            l for l in letters
            if st.checkbox(f"{l}) {q['options'][l]}", value=l in prev,
                           disabled=answered, key=f"{answer_key}_{l}")
        ]
        choice = picks if len(picks) == need else None
        if not answered and picks and choice is None:
            st.caption(f"Zaznaczono {len(picks)} z {need}.")
    else:
        choice = st.radio(
            "Your answer",
            letters,
            format_func=lambda l: f"{l}) {q['options'][l]}",
            index=letters.index(qs["chosen"]) if answered else None,
            disabled=answered,
            key=answer_key,
        )

    if not answered:
        if st.button("✅ Sprawdź / Check", type="primary", disabled=choice is None):
            if source == SOURCE_BANK:
                exp = {"explanation_pl": q["explanation_pl"], "explanation_en": q["explanation_en"]}
            else:
                with st.spinner("Claude przygotowuje wyjaśnienie (PL + EN)…"):
                    try:
                        exp = generate_explanation(module["title"], module["content"], q, choice)
                    except ClaudeServiceError as e:
                        st.error(str(e))
                        return
            qs["chosen"] = choice
            qs["explanation"] = exp
            if is_correct(q, choice):
                qs["correct"] += 1
            st.rerun()
        return

    if is_correct(q, qs["chosen"]):
        st.success(f"✅ Dobrze! / Correct! Odpowiedź: {fmt_answer(q['correct'])}")
    else:
        st.error(f"❌ Źle / Wrong. Wybrano {fmt_answer(qs['chosen'])}, "
                 f"poprawna: {fmt_answer(q['correct'])}")

    tab_pl, tab_en = st.tabs(["🇵🇱 Wyjaśnienie (PL)", "🇬🇧 Explanation (EN)"])
    with tab_pl:
        st.markdown(qs["explanation"]["explanation_pl"])
    with tab_en:
        st.markdown(qs["explanation"]["explanation_en"])

    if st.button("➡️ Kolejne / Next", type="primary"):
        next_question(qs, source, difficulty)
        st.rerun()


tab_summary, tab_focus, tab_quiz = st.tabs(
    ["📘 Streszczenie / Summary", "🎯 Na egzamin / Exam focus", "📝 Quiz"],
    key="main_tabs",
    on_change="rerun",
)
with tab_summary:
    show_summary()
with tab_focus:
    show_exam_focus()
with tab_quiz:
    show_quiz()
