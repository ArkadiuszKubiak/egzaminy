"""Opcjonalne wywołania Claude API (gdy ustawiony jest ANTHROPIC_API_KEY).

Aplikacja działa bez API, korzystając z gotowych plików w data/.
Ten moduł służy do generowania nowych pytań / streszczeń na żywo.
"""

from __future__ import annotations

import json
import os
import random

import anthropic

MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"
LETTERS = ["A", "B", "C", "D"]
DEFAULT_EXAM = "Claude Certified Developer – Foundations"

_client: anthropic.Anthropic | None = None


class ClaudeServiceError(RuntimeError):
    """Błąd, który można pokazać użytkownikowi."""


def api_available() -> bool:
    return bool(os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"))


def _get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        _client = anthropic.Anthropic()
    return _client


def _call_json(system: str, user: str, schema: dict, effort: str = "medium") -> dict:
    """Jedno wywołanie z wymuszonym formatem JSON (structured outputs)."""
    try:
        response = _get_client().beta.messages.create(
            model=MODEL,
            max_tokens=16000,
            betas=[FALLBACK_BETA],
            fallbacks="default",
            output_config={
                "effort": effort,
                "format": {"type": "json_schema", "schema": schema},
            },
            system=system,
            messages=[{"role": "user", "content": user}],
        )
    except anthropic.AuthenticationError as e:
        raise ClaudeServiceError(
            "Brak lub nieprawidłowy klucz API. Ustaw zmienną środowiskową ANTHROPIC_API_KEY."
        ) from e
    except anthropic.RateLimitError as e:
        raise ClaudeServiceError("Przekroczono limit zapytań (429). Spróbuj za chwilę.") from e
    except anthropic.BadRequestError as e:
        raise ClaudeServiceError(f"Błędne zapytanie: {e.message}") from e
    except anthropic.APIStatusError as e:
        raise ClaudeServiceError(f"Błąd API ({e.status_code}): {e.message}") from e
    except anthropic.APIConnectionError as e:
        raise ClaudeServiceError("Błąd połączenia z API. Sprawdź internet.") from e

    if response.stop_reason == "refusal":
        raise ClaudeServiceError("Model odmówił odpowiedzi. Spróbuj ponownie.")
    if response.stop_reason == "max_tokens":
        raise ClaudeServiceError("Odpowiedź została ucięta (max_tokens). Spróbuj ponownie.")

    text = "".join(b.text for b in response.content if b.type == "text")
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise ClaudeServiceError("Nie udało się odczytać odpowiedzi modelu (JSON).") from e


def _module_block(title: str, content: str) -> str:
    return f'<module title="{title}">\n{content}\n</module>'


# ---------------------------------------------------------------- streszczenie

SUMMARY_SCHEMA = {
    "type": "object",
    "properties": {"summary_pl": {"type": "string"}, "summary_en": {"type": "string"}},
    "required": ["summary_pl", "summary_en"],
    "additionalProperties": False,
}


def generate_summary(title: str, content: str, exam: str = DEFAULT_EXAM) -> dict:
    system = (
        "Jesteś doświadczonym trenerem przygotowującym kandydatów do egzaminu "
        f"{exam}. Tworzysz materiały powtórkowe "
        "wyłącznie na podstawie dostarczonej treści modułu."
    )
    user = (
        f"{_module_block(title, content)}\n\n"
        "Przygotuj streszczenie tego modułu z wyjaśnieniami kluczowych pojęć, w dwóch "
        "wersjach językowych: polskiej (summary_pl) i angielskiej (summary_en), o tej samej "
        "treści. Format Markdown: nagłówek ### dla każdej lekcji, punkty z pojęciami i "
        "krótkim wyjaśnieniem 'dlaczego to ważne', typowe pułapki egzaminacyjne, na końcu "
        "'Najważniejsze do zapamiętania' / 'Key takeaways'. Nazwy parametrów API zostaw "
        "w oryginale w `backtickach`."
    )
    return _call_json(system, user, SUMMARY_SCHEMA, effort="medium")


# ---------------------------------------------------------------- pytanie quizowe

QUESTION_SCHEMA = {
    "type": "object",
    "properties": {
        "topic": {"type": "string"},
        "question": {"type": "string"},
        "options": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"text": {"type": "string"}, "is_correct": {"type": "boolean"}},
                "required": ["text", "is_correct"],
                "additionalProperties": False,
            },
        },
    },
    "required": ["topic", "question", "options"],
    "additionalProperties": False,
}


def generate_question(
    title: str, content: str, previous_topics: list[str], exam: str = DEFAULT_EXAM
) -> dict:
    """Zwraca pytanie w formacie bazy: {topic, question, options{A-D}, correct}."""
    avoid = "\n".join(f"- {t}" for t in previous_topics[-30:]) or "- (none)"
    system = (
        f"You write exam questions for the {exam} "
        "certification. Single-answer multiple choice, based only on the module content."
    )
    user = (
        f"{_module_block(title, content)}\n\n"
        "Write ONE scenario-based multiple-choice question in English based on this module, "
        "in the style of the real certification exam:\n"
        "- Stem of 4-6 sentences: a concrete organization (e.g. a regional health plan, a "
        "lending platform, a transit agency, a B2B SaaS), what it built, concrete evidence "
        "(numbers, percentages, traces, logs, audit results), what the team already tried, "
        "and a constraint (deadline, budget, compliance, 'without slowing X'). End with a "
        "question such as 'Which change best...?' or 'Which action should the team take first?'.\n"
        "- Exactly 4 options, exactly one with is_correct=true, each a full sentence of similar "
        "length that states an action and its rationale ('..., so that ...').\n"
        "- Distractors are plausible but flawed: a prompt instruction instead of an enforced "
        "control, a bigger model instead of fixing the cause, a fix that treats a symptom, "
        "detection after harm instead of prevention, an overcorrection, or one that breaks "
        "a constraint stated in the stem.\n"
        "- topic: short name of the concept tested.\n"
        f"- Avoid topics already asked:\n{avoid}"
    )
    for _ in range(2):
        q = _call_json(system, user, QUESTION_SCHEMA, effort="medium")
        options = q.get("options", [])
        if len(options) == 4 and sum(o["is_correct"] for o in options) == 1:
            random.shuffle(options)
            return {
                "id": f"api-{random.randint(0, 10**9)}",
                "topic": q["topic"],
                "question": q["question"],
                "options": {l: o["text"] for l, o in zip(LETTERS, options)},
                "correct": next(l for l, o in zip(LETTERS, options) if o["is_correct"]),
            }
    raise ClaudeServiceError("Model zwrócił niepoprawne pytanie. Kliknij ponownie.")


# ---------------------------------------------------------------- wyjaśnienie

EXPLANATION_SCHEMA = {
    "type": "object",
    "properties": {"explanation_pl": {"type": "string"}, "explanation_en": {"type": "string"}},
    "required": ["explanation_pl", "explanation_en"],
    "additionalProperties": False,
}


def generate_explanation(title: str, content: str, question: dict, chosen: str) -> dict:
    opts = "\n".join(f"{l}) {t}" for l, t in question["options"].items())
    correct = question["correct"]
    if isinstance(correct, list):
        correct = ", ".join(sorted(correct)) + " (select two)"
    if isinstance(chosen, list):
        chosen = ", ".join(sorted(chosen))
    system = (
        "Jesteś trenerem egzaminacyjnym. Wyjaśniasz odpowiedzi na pytania quizowe, "
        "opierając się na treści modułu."
    )
    user = (
        f"{_module_block(title, content)}\n\n"
        f"Question: {question['question']}\n{opts}\n\n"
        f"Correct answer: {correct}. Learner chose: {chosen}.\n\n"
        "Napisz wyjaśnienie po polsku (explanation_pl) i po angielsku (explanation_en), "
        "o tej samej treści, w Markdown, w układzie: '**Uzasadnienie.**' / '**Reasoning.**' "
        "(akapit o przyczynie problemu w scenariuszu), potem osobny akapit dla każdej opcji "
        "('**Dlaczego A jest poprawna/błędna.**' / '**Why A is correct/incorrect.**'), "
        "na końcu '**Jak rozpoznać.**' / '**Exam cue.**' z jedną wskazówką na egzamin. "
        "Szczególnie wyjaśnij opcję wybraną przez kursanta, jeśli jest błędna."
    )
    return _call_json(system, user, EXPLANATION_SCHEMA, effort="low")
