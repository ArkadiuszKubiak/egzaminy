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
import time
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
        "sim": {
            "items": 53, "minutes": 120, "multi": None, "pass_pct": 72,
            "source": "Oficjalny przewodnik CCDV-F v1.1: 53 pytania, 120 minut, próg 720/1000.",
            "pass_note": "Oficjalny próg to 720 w skali 100–1000; tutaj przybliżenie: 72% poprawnych.",
        },
    },
    "professional": {
        "label": "Professional",
        "name": "Claude Certified Developer – Professional",
        "root": BASE / "professional",
        "sim": {
            "items": 70, "minutes": 120, "multi": 14, "pass_pct": 72,
            "source": "Test próbny CCDV-P zgodny z przewodnikiem v1.0: 70 pytań, 120 minut, 14 × „Select two”.",
            "pass_note": "Oficjalny próg nie jest znany; przyjęto 72% jak w Foundations.",
        },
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
mode = st.sidebar.segmented_control(
    "Tryb / Mode",
    ["study", "exam"],
    format_func=lambda m: {"study": "Nauka", "exam": "Egzamin próbny"}[m],
    default="study",
    key="mode",
) or "study"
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
module_id = next(iter(modules))
if mode == "study":
    module_id = st.sidebar.radio(
        "Moduł / Module",
        list(modules),
        format_func=lambda m: f"{modules[m]['title']} · {len(load_bank(m))} pyt.",
        key=f"module_{exam_id}",
    )
    st.sidebar.caption(f"Razem w bazie: {sum(len(load_bank(m)) for m in modules)} pytań")
    st.title(modules[module_id]["title"])
module = modules[module_id]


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


def available_pool(bank: list[dict]) -> list[dict]:
    seen = seen_ids(module_id)
    return [q for q in bank if q["id"] not in seen]


def next_question(qs: dict, source: str) -> None:
    if source == SOURCE_BANK:
        pool = available_pool(load_bank(module_id))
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

    if source == SOURCE_BANK:
        left = len(available_pool(bank))
        st.sidebar.caption(
            f"Pytań w bazie: {len(bank)} · wykorzystane w tej sesji: "
            f"{len(seen_ids(module_id))} · pozostało: {left}"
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
                "Wykorzystano wszystkie pytania z tego modułu w tej sesji. "
                "Wyczyść historię, aby zacząć od nowa.",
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
            next_question(qs, source)
            st.rerun()
        return

    q = qs["question"]
    st.subheader(f"Question {qs['asked']}")
    st.caption(f"Topic: {q['topic']}")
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
        next_question(qs, source)
        st.rerun()


# ---------------------------------------------------------------- egzamin próbny

def sim_state() -> dict:
    return st.session_state.setdefault("sim", {}).setdefault(exam_id, {"status": "setup", "attempt": 0})


def build_exam(cfg: dict) -> list[dict]:
    """Losuje pytania po równo z każdego modułu (wagi domen CCDV-P nie są znane),
    z zadaną liczbą pytań 'Select two', i miesza kolejność jak na egzaminie."""
    banks = {m: b for m in modules if (b := load_bank(m))}
    mids = list(banks)
    n = min(cfg["items"], sum(len(b) for b in banks.values()))
    counts = {m: n // len(mids) for m in mids}
    for m in random.sample(mids, n % len(mids)):
        counts[m] += 1
    target = cfg.get("multi")
    multi_counts: dict[str, int] = {}
    if target:
        multi_counts = {m: target // len(mids) for m in mids}
        for m in random.sample(mids, target % len(mids)):
            multi_counts[m] += 1
    picked = []
    for m in mids:
        bank = banks[m]
        if not target:
            sel = random.sample(bank, min(counts[m], len(bank)))
        else:
            multi = [q for q in bank if is_multi(q)]
            single = [q for q in bank if not is_multi(q)]
            k = min(multi_counts[m], len(multi), counts[m])
            sel = random.sample(multi, k) + random.sample(single, min(counts[m] - k, len(single)))
        picked += [{**q, "module": m} for q in sel]
    random.shuffle(picked)
    return picked


def sim_answered(sim: dict, i: int) -> bool:
    a = sim["answers"].get(i)
    q = sim["questions"][i]
    if is_multi(q):
        return isinstance(a, list) and len(a) == len(q["correct"])
    return a is not None


def sim_finish(sim: dict) -> None:
    if sim["status"] == "running":
        sim["status"] = "done"
        sim["finished"] = min(time.time(), sim["deadline"])


def sim_go(sim: dict, i: int, view: str = "question") -> None:
    sim.update(current=i, view=view)


def fmt_duration(seconds: float) -> str:
    m, s = divmod(int(max(seconds, 0)), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}"


TIMER_HTML = """
<div style="font-size:0.875rem;opacity:0.7">Pozostały czas / Time left</div>
<div id="{id}" style="font-size:2rem;font-variant-numeric:tabular-nums">{text}</div>
<script>
(() => {{
  const end = Date.now() + {left_ms};
  const t = setInterval(() => {{
    const el = document.getElementById("{id}");
    if (!el) {{ clearInterval(t); return; }}
    const s = Math.max(0, Math.round((end - Date.now()) / 1000));
    const p = n => String(n).padStart(2, "0");
    el.textContent = `${{Math.floor(s / 3600)}}:${{p(Math.floor(s / 60) % 60)}}:${{p(s % 60)}}`;
    el.style.color = s < 600 ? "#d33" : "";
  }}, 1000);
}})();
</script>
"""


def sim_timer(sim: dict) -> None:
    """Odliczanie działa w przeglądarce (bez przeładowań co sekundę, które
    gubiły kliknięcia w panelu). Serwer budzi się raz, w chwili końca czasu."""
    left = sim["deadline"] - time.time()
    timer_id = f"sim-timer-{exam_id}-{sim['attempt']}"
    st.html(
        TIMER_HTML.format(id=timer_id, text=fmt_duration(left), left_ms=int(left * 1000)),
        unsafe_allow_javascript=True,
    )

    @st.fragment(run_every=max(left, 0) + 1)
    def expire() -> None:
        if time.time() >= sim["deadline"] and sim["status"] == "running":
            sim_finish(sim)
            st.rerun(scope="app")

    expire()


@st.dialog("Zakończyć egzamin? / End exam?")
def confirm_finish(sim: dict) -> None:
    n = len(sim["questions"])
    unanswered = sum(not sim_answered(sim, i) for i in range(n))
    flagged = len(sim["flags"])
    if unanswered or flagged:
        st.warning(f"Bez odpowiedzi: **{unanswered}** · oznaczone do przeglądu: **{flagged}**.")
    st.write("Po zakończeniu nie można już zmieniać odpowiedzi.")
    if st.button("Tak, zakończ egzamin", type="primary", icon=":material/done_all:"):
        sim_finish(sim)
        st.rerun()


def show_sim_setup(sim: dict, cfg: dict) -> None:
    st.title(f"Egzamin próbny · {EXAM['name']}")
    with st.container(horizontal=True):
        st.metric("Pytania", cfg["items"], border=True)
        st.metric("Czas", f"{cfg['minutes']} min", border=True)
        st.metric("Select two", cfg["multi"] if cfg["multi"] else "losowo", border=True)
        st.metric("Próg zaliczenia", f"{cfg['pass_pct']}%", border=True)
    st.caption(f"{cfg['source']} {cfg['pass_note']}")
    st.markdown(
        "- Pytania są losowane po równo ze wszystkich modułów i wymieszane.\n"
        "- Między pytaniami można przechodzić **Wstecz / Dalej** i wracać do dowolnego pytania z ekranu **Przegląd**.\n"
        "- Pytanie można **oznaczyć do przeglądu** i wrócić do niego później.\n"
        "- Odpowiedzi można zmieniać do końca egzaminu. Wynik i wyjaśnienia pojawiają się dopiero po zakończeniu.\n"
        "- Po upływie czasu egzamin kończy się automatycznie; pytania bez odpowiedzi liczą się jako błędne.\n"
        "- Pytanie „Select two” daje punkt tylko za obie poprawne odpowiedzi."
    )
    rows = [
        {"Moduł": modules[m]["title"], "Pytań w bazie": len(b),
         "W tym Select two": sum(is_multi(q) for q in b)}
        for m in modules if (b := load_bank(m))
    ]
    st.dataframe(rows, hide_index=True, alt="Liczba pytań w bazie w każdym module")
    polish = st.toggle("Pomoc PL i słowniczek w trakcie egzaminu (na prawdziwym egzaminie jej nie ma)")
    if st.button("Rozpocznij egzamin / Start exam", type="primary", icon=":material/play_arrow:"):
        now = time.time()
        sim.update(
            status="running", questions=build_exam(cfg), answers={}, flags=set(), current=0,
            view="question", started=now, deadline=now + cfg["minutes"] * 60,
            polish=polish, attempt=sim["attempt"] + 1,
        )
        st.rerun()


def show_sim_question(sim: dict) -> None:
    n = len(sim["questions"])
    i = sim["current"]
    q = sim["questions"][i]
    prefix = f"sim_{exam_id}_{sim['attempt']}_{i}"

    with st.container(horizontal=True, vertical_alignment="center"):
        st.subheader(f"Question {i + 1} of {n}")
        flag_key = f"{prefix}_flag"

        def toggle_flag() -> None:
            if st.session_state[flag_key]:
                sim["flags"].add(i)
            else:
                sim["flags"].discard(i)

        st.toggle("Oznacz do przeglądu / Flag", value=i in sim["flags"], key=flag_key,
                  on_change=toggle_flag, width="content")
    st.markdown(q["question"])
    if sim["polish"]:
        show_polish_help(q)

    letters = list(q["options"])
    saved = sim["answers"].get(i)
    if is_multi(q):
        need = len(q["correct"])
        st.markdown(f"**Select {NUMBER_WORDS.get(need, need)}.** / Zaznacz {need}.")
        keys = [f"{prefix}_{l}" for l in letters]

        def save_multi() -> None:
            sim["answers"][i] = [l for l, k in zip(letters, keys) if st.session_state.get(k)]

        for l, k in zip(letters, keys):
            st.checkbox(f"{l}) {q['options'][l]}", value=l in (saved or []), key=k, on_change=save_multi)
        picked = len(sim["answers"].get(i) or [])
        if picked and picked != need:
            st.caption(f":orange[Zaznaczono {picked} z {need}, pytanie nie liczy się jako odpowiedziane.]")
    else:
        key = f"{prefix}_radio"

        def save_single() -> None:
            sim["answers"][i] = st.session_state[key]

        st.radio(
            "Your answer", letters,
            format_func=lambda l: f"{l}) {q['options'][l]}",
            index=letters.index(saved) if saved in letters else None,
            key=key, on_change=save_single,
        )

    with st.container(horizontal=True):
        st.button("Wstecz / Previous", icon=":material/arrow_back:", disabled=i == 0,
                  on_click=sim_go, args=(sim, i - 1))
        if i < n - 1:
            st.button("Dalej / Next", icon=":material/arrow_forward:", type="primary",
                      on_click=sim_go, args=(sim, i + 1))
        st.button("Przegląd / Review", icon=":material/grid_view:",
                  type="primary" if i == n - 1 else "secondary",
                  on_click=sim_go, args=(sim, i, "review"))


def show_sim_review(sim: dict) -> None:
    n = len(sim["questions"])
    answered = [i for i in range(n) if sim_answered(sim, i)]
    unanswered = [i for i in range(n) if i not in set(answered)]
    st.subheader("Przegląd / Review")
    with st.container(horizontal=True):
        st.metric("Odpowiedziane", f"{len(answered)} / {n}", border=True)
        st.metric("Bez odpowiedzi", len(unanswered), border=True)
        st.metric("Oznaczone", len(sim["flags"]), border=True)
    show = st.segmented_control(
        "Pokaż / Show", ["all", "unanswered", "flagged"],
        format_func=lambda f: {"all": "Wszystkie", "unanswered": "Bez odpowiedzi", "flagged": "Oznaczone"}[f],
        default="all", key="sim_review_filter",
    ) or "all"
    idxs = {"all": range(n), "unanswered": unanswered, "flagged": sorted(sim["flags"])}[show]
    st.caption(":material/flag: oznaczone · :material/check_circle: odpowiedziane · "
               ":material/radio_button_unchecked: bez odpowiedzi. Kliknij numer, aby przejść do pytania.")
    with st.container(horizontal=True):
        for i in idxs:
            icon = (":material/flag:" if i in sim["flags"]
                    else ":material/check_circle:" if sim_answered(sim, i)
                    else ":material/radio_button_unchecked:")
            st.button(f"{i + 1}", icon=icon, key=f"sim_go_{i}", on_click=sim_go, args=(sim, i))
    if not idxs:
        st.info("Brak pytań w tym widoku.")
    st.divider()
    if st.button("Zakończ egzamin / End exam", type="primary", icon=":material/done_all:"):
        confirm_finish(sim)


def show_sim_results(sim: dict, cfg: dict) -> None:
    qs = sim["questions"]
    n = len(qs)
    ok = [is_correct(q, sim["answers"].get(i)) for i, q in enumerate(qs)]
    pct = round(100 * sum(ok) / n) if n else 0
    passed = pct >= cfg["pass_pct"]
    st.title(f"Wynik egzaminu próbnego · {EXAM['label']}")
    if passed:
        st.success(f"Wynik {pct}% (próg {cfg['pass_pct']}%).", title="Zaliczony / Pass", icon=":material/verified:")
    else:
        st.error(f"Wynik {pct}% (próg {cfg['pass_pct']}%).", title="Niezaliczony / Fail", icon=":material/cancel:")
    multi_idx = [i for i, q in enumerate(qs) if is_multi(q)]
    with st.container(horizontal=True):
        st.metric("Poprawne", f"{sum(ok)} / {n}", border=True)
        st.metric("Bez odpowiedzi", sum(not sim_answered(sim, i) for i in range(n)), border=True)
        st.metric("Select two", f"{sum(ok[i] for i in multi_idx)} / {len(multi_idx)}", border=True)
        st.metric("Czas", fmt_duration(sim["finished"] - sim["started"]), border=True)
    st.caption(cfg["pass_note"])

    st.subheader("Wynik per moduł / By domain")
    rows = []
    for m in modules:
        idx = [i for i, q in enumerate(qs) if q["module"] == m]
        if idx:
            good = sum(ok[i] for i in idx)
            rows.append({"Moduł": modules[m]["title"], "Pytania": len(idx), "Poprawne": good,
                         "Wynik": good / len(idx)})
    st.dataframe(
        rows, hide_index=True, alt="Wynik egzaminu próbnego w podziale na moduły",
        column_config={"Wynik": st.column_config.ProgressColumn(format="percent", min_value=0, max_value=1)},
    )

    st.subheader("Odpowiedzi / Answers")
    show = st.segmented_control(
        "Pokaż / Show", ["wrong", "all", "flagged"],
        format_func=lambda f: {"wrong": "Błędne", "all": "Wszystkie", "flagged": "Oznaczone"}[f],
        default="wrong", key="sim_result_filter",
    ) or "wrong"
    for i, q in enumerate(qs):
        if (show == "wrong" and ok[i]) or (show == "flagged" and i not in sim["flags"]):
            continue
        chosen = sim["answers"].get(i)
        icon = ":material/check_circle:" if ok[i] else ":material/cancel:"
        flag = " · :material/flag:" if i in sim["flags"] else ""
        with st.expander(f"{i + 1}. {q['topic']}{flag}", icon=icon):
            st.markdown(q["question"])
            correct = q["correct"] if is_multi(q) else [q["correct"]]
            mine = chosen if isinstance(chosen, list) else [chosen] if chosen else []
            for l, text in q["options"].items():
                mark = " :green[**✓ poprawna**]" if l in correct else ""
                mark += " :blue[**← Twoja**]" if l in mine else ""
                st.markdown(f"**{l})** {text}{mark}")
            st.caption(f"Twoja odpowiedź: {fmt_answer(chosen) if mine else '—'} · "
                       f"poprawna: {fmt_answer(q['correct'])} · {modules[q['module']]['title']}")
            tab_pl, tab_en = st.tabs(["🇵🇱 Wyjaśnienie (PL)", "🇬🇧 Explanation (EN)"])
            with tab_pl:
                st.markdown(q["explanation_pl"])
            with tab_en:
                st.markdown(q["explanation_en"])
    if st.button("Nowy egzamin / New exam", type="primary", icon=":material/restart_alt:"):
        sim["status"] = "setup"
        st.rerun()


def show_exam_sim() -> None:
    cfg = EXAM["sim"]
    sim = sim_state()
    if sim["status"] == "running" and time.time() >= sim["deadline"]:
        sim_finish(sim)
    if sim["status"] == "setup":
        show_sim_setup(sim, cfg)
        return
    if sim["status"] == "done":
        show_sim_results(sim, cfg)
        return

    n = len(sim["questions"])
    with st.sidebar:
        sim_timer(sim)
        done = sum(sim_answered(sim, i) for i in range(n))
        st.progress(done / n, text=f"Odpowiedziane: {done} / {n} · oznaczone: {len(sim['flags'])}")
        st.button("Przegląd / Review", icon=":material/grid_view:", width="stretch",
                  on_click=sim_go, args=(sim, sim["current"], "review"))
        if st.button("Zakończ egzamin / End exam", icon=":material/done_all:", width="stretch"):
            confirm_finish(sim)
        st.caption("Po przełączeniu na „Nauka” egzamin czeka w tle, ale czas nadal płynie.")
    if sim["view"] == "review":
        show_sim_review(sim)
    else:
        show_sim_question(sim)


if mode == "exam":
    show_exam_sim()
else:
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
