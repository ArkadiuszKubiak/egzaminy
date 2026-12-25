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
    # nazwy własne
    r"Foundations": "Faundejszyns",
    r"Amazon Bedrock": "Amazon Bedrok",
    r"Google Vertex AI": "Gugyl Werteks ej aj",
    r"Vertex AI": "Werteks ej aj",
    r"Google Cloud": "Gugyl Klałd",
    r"Microsoft Foundry": "Majkrosoft Faundry",
    r"LangGraph": "Lang Graf",
    r"PydanticAI": "Pajdentik ej aj",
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
    r"OAuth": "oł aut",
    # API
    r"Models API": "Modyls ej pi aj",
    r"Files API": "Fajls ej pi aj",
    r"anthropic version": "antropik werżyn",
    r"inference geo": "inferens dżio",
    r"max tokens": "maks tołkens",
    r"budget tokens": "badżet tołkens",
    r"task budget": "task badżet",
    r"stop sequences": "stop sikłensys",
    r"stop sequence": "stop sikłens",
    r"end turn": "end tern",
    r"is error": "iz eror",
    r"wartość auto": "Wartość oto",
    r"wartość none": "Wartość nan",
    r"extended thinking": "ekstended tinking",
    r"adaptive": "adaptiw",
    r"temperature": "tempreczer",
    r"top p": "top pi",
    r"top k": "top kej",
    # prompty i kontekst
    r"context window": "kontekst łindoł",
    r"context engineering": "kontekst endżiniring",
    r"zero shot": "ziro szot",
    r"single shot": "singyl szot",
    r"just in time retrieval": "dżast in tajm ritriwal",
    r"contextual retrieval": "kontekstjual ritriwal",
    r"compaction": "kompakszyn",
    # agenci
    r"prompt chaining": "prompt czejning",
    r"parallelization": "paralelizejszyn",
    r"orchestrator workers": "orkiestrejtor łorkers",
    r"evaluator optimizer": "iwaluejtor optimajzer",
    # Claude Code i MCP
    r"explore, plan, code i commit": "eksplor, plen, kołd i komit",
    r"tryb auto": "Tryb oto",
    r"slash command": "slesz komand",
    r"tools": "tuls",
    r"resources": "risorsys",
    r"streamable HTTP": "strimabyl ha te te pe",
    r"local": "lołkal",
    r"project": "prodżekt",
    r"user": "juzer",
    # jakość, bezpieczeństwo, wdrożenia
    r"eval": "iwal",
    r"LLM as judge": "el el em ez dżadż",
    r"pass at k": "pas et kej",
    r"pass do potęgi k": "pas do potęgi ka",
    r"tracing": "trejsing",
    r"least privilege": "list priwilydż",
    r"confused deputy": "konfjuzd depiuti",
    r"jailbreak": "dżejlbrejk",
    r"threat modeling": "tret modeling",
    r"discovery": "diskawery",
    r"test A B": "test a be",
    r"data residency": "dejta rezidensi",
    # programowanie
    r"JSON Schema": "dżejson skima",
    r"patch": "pecz",
    r"delete": "dilit",
    r"async i await": "ejsink i ełejt",
    r"server sent events": "serwer sent iwents",
    r"websocket(\w*)": r"łebsoket\1",
    r"webhook(\w*)": r"łebhuk\1",
    r"test driven development": "test driwen dewelopment",
}
audio.LEXICON_PL = {**audio.LEXICON_PL, **{rf"\b{k}\b": v for k, v in LEXICON.items()}}

if __name__ == "__main__":
    audio.main()
