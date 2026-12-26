"""Audiobook CCDV-F (Foundations) z rozdziałów w rozdzialy/*.md.

Korzysta z kodu w professional/ebook/make_audiobook.py (te same opcje), zmienia tytuł,
okładkę i katalogi oraz dodaje wymowę terminów, których nie ma w książce Professional.

Uruchomienie:  python make_audiobook.py --name CCDV-F_audiobook_Marek
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "professional" / "ebook"))
import make_audiobook as audio  # noqa: E402

audio.SRC = HERE / "rozdzialy"
audio.OUT = HERE / "audiobook"
audio.CACHE = audio.OUT / "_cache"
audio.TITLE = "Claude Certified Developer – Foundations. Przygotowanie do egzaminu"
audio.LEVEL = "Foundations"
audio.CODE = "CCDV-F"

# Terminy, których nie ma w słowniku wspólnym LEXICON_PL. Dłuższe hasła są stosowane
# przed krótszymi, a wielkość liter ma znaczenie tylko w skrótach (np. "CD").
LEXICON = {
    r"metadata": "meta data",
    r"bota": "bot-a",
    r"Amazona": "Amazon-a",
    r"print": "prynt",
    # nazwy własne
    r"Foundations": "Faundejszyns",
    r"Amazon Bedrock": "Amazon Bedrok",
    r"LangGraph": "Lang Graf",
    r"PydanticAI": "Pajdantik ej aj",
    r"Strands": "Strends",
    r"TypeScript(\w*)": r"Tajpskrypt\1",
    r"Python(\w*)": r"Pajton\1",
    r"Javy i Go": "Dżawy i Goł",
    r"Javy": "Dżawy",
    # skróty
    r"PDF": "pe de ef",
    r"XML": "iks em el",
    r"SSO": "es es o",
    r"REST": "rest",
    r"CD": "ce de",
    r"stdio": "es te de i o",
    r"OAuth": "ołof",
    # API
    r"Models API": "Modyls ej pi aj",
    r"Files API": "Fajls ej pi aj",
    r"inference geo": "inferens dżio",
    r"task budget": "task badżet",
    r"is error": "yzerror",
    r"adaptive": "adaptiw",
    r"temperature": "tempreczer",
    r"top p": "top pi",
    r"top k": "top kej",
    # prompty i kontekst
    r"context engineering": "context endżiniring",
    r"single shot": "singel szot",
    r"just in time retrieval": "dżast in tajm ritriwal",
    r"compaction": "kompakszyn",
    # Claude Code i MCP
    r"resources": "ri sorsys",
    r"local": "lołkal",
    r"project": "prodżekt",
    # jakość, bezpieczeństwo, wdrożenia
    r"eval": "iwal",
    r"LLM as judge": "el el em as dżadż",
    r"pass at k": "pas et kej",
    r"pass do potęgi k": "pas do potęgi ka",
    r"discovery": "diskawery",
    r"test A B": "test a be",
    r"data residency": "dejta residency",
    # programowanie
    r"JSON Schema": "dżejson skima",
    r"patch": "pecz",
    r"delete": "dilit",
    r"async i await": "ejsynk i ełejt",
    r"server sent events": "serwer sent iwents",
    r"websocket(\w*)": r"web socket\1",
    r"webhook(\w*)": r"web hook\1",
}
audio.LEXICON_PL = {**audio.LEXICON_PL, **{rf"\b{k}\b": v for k, v in LEXICON.items()}}

if __name__ == "__main__":
    audio.main()
