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

# Zastosowane przed słownikiem bazowym, bez rozróżniania wielkości liter.
# Dłuższe frazy muszą stać przed pojedynczymi słowami.
LEXICON = {
    r"Claude Certified Developer": "Klod Sertifajd Diweloper",
    r"Claude Agent SDK": "Klod Ejdżent es di kej",
    r"Agent SDK": "Ejdżent es di kej",
    r"SDK": "es di kej",
    r"Foundations": "Faundejszyns",
    r"Message Batches API": "Mesydż Baczys ej pi aj",
    r"Messages API": "Mesydżys ej pi aj",
    r"Models API": "Models ej pi aj",
    r"Files API": "Fajls ej pi aj",
    r"API": "ej pi aj",
    r"messages": "mesydżys",
    r"Model Context Protocol": "Model Kontekst Protokol",
    r"context window": "kontekst łindoł",
    r"context engineering": "kontekst endżiniring",
    r"count tokens": "kaunt toukens",
    r"max tokens": "maks toukens",
    r"budget tokens": "badżet toukens",
    r"task budget": "task badżet",
    r"stop sequences": "stop sikłensys",
    r"stop sequence": "stop sikłens",
    r"end turn": "end tern",
    r"extended thinking": "ekstended tinking",
    r"adaptive": "adaptiw",
    r"temperature": "tempreczer",
    r"top p": "top pi",
    r"top k": "top kej",
    r"Citations": "Sajtejszyns",
    r"output config": "autput konfig",
    r"structured outputs": "strakczerd autputs",
    r"metadata": "metadata",
    r"anthropic version": "antropik werżyn",
    r"parse": "pars",
    r"prefill": "prifil",
    r"zero shot": "ziro szot",
    r"single shot": "singyl szot",
    r"just in time retrieval": "dżast in tajm ritriwal",
    r"compaction": "kompakszyn",
    r"prompt chaining": "prompt czejning",
    r"routing": "ruting",
    r"parallelization": "paralelizejszyn",
    r"orchestrator workers": "orkiestrejtor łorkers",
    r"evaluator optimizer": "ewaluejtor optimajzer",
    r"is error": "iz eror",
    r"LangGraph": "Lang Graf",
    r"PydanticAI": "Pajdentik ej aj",
    r"Strands": "Strends",
    r"framework(\w*)": r"frejmłork\1",
    r"auto to wartość": "oto to wartość",
    r"tryb auto": "tryb oto",
    r"git": "git",
    r"explore": "eksplor",
    r"allow": "alał",
    r"deny": "dinaj",
    r"slash command": "slesz komand",
    r"tools": "tuls",
    r"resources": "risorsys",
    r"streamable HTTP": "strimabyl ha te te pe",
    r"HTTP": "ha te te pe",
    r"stdio": "es te de i o",
    r"OAuth": "ou aut",
    r"local, czyli": "loukal, czyli",
    r"project, czyli": "prodżekt, czyli",
    r"user, czyli": "juzer, czyli",
    r"MCP": "em si pi",
    r"punkt json": "punkt dżejson",
    r"JSON Schema": "dżejson skima",
    r"JSON": "dżejson",
    r"PDF": "pe de ef",
    r"XML": "iks em el",
    r"LLM as judge": "el el em ez dżadż",
    r"eval": "iwal",
    r"pass at k": "pas et ka",
    r"pass do potęgi": "pas do potęgi",
    r"tracing": "trejsing",
    r"workload identity federation": "łorkloud ajdentiti federejszyn",
    r"zero data retention": "ziro dejta ritenszyn",
    r"reranking": "rirenking",
    r"least privilege": "list priwilydż",
    r"prompt injection": "prompt indżekszyn",
    r"confused deputy": "konfjuzd depiuti",
    r"jailbreak": "dżejlbrejk",
    r"threat modeling": "tret modeling",
    r"PII": "pe i i",
    r"markdown": "markdałn",
    r"discovery": "diskawery",
    r"feature flag": "ficzer fleg",
    r"rollback": "rolbek",
    r"test A B": "test a be",
    r"Amazon Bedrock": "Amazon Bedrok",
    r"Bedrock": "Bedrok",
    r"Google Vertex AI": "Gugyl Werteks ej aj",
    r"Vertex AI": "Werteks ej aj",
    r"Google Cloud": "Gugyl Klaud",
    r"Microsoft Foundry": "Majkrosoft Faundry",
    r"Foundry": "Faundry",
    r"TypeScript(\w*)": r"Tajpskrypt\1",
    r"TypeScripcie": "Tajpskrypcie",
    r"Python(\w*)": r"Pajton\1",
    r"asystenta AI": "asystenta ej aj",
    r"aplikacji AI": "aplikacji ej aj",
    r"REST": "rest",
    r"async i await": "ejsink i ełejt",
    r"server sent events": "serwer sent iwents",
    r"websocket(\w*)": r"łebsoket\1",
    r"webhook(\w*)": r"łebhuk\1",
    r"code review": "koud riwju",
    r"test driven development": "test driwen dewelopment",
    r"delete": "dilit",
    r"patch": "pecz",
    r"requeście": "rikłeście",
    r"CD": "ce de",
    r"CCDV-F": "ce ce de fał ef",
    r"e-mail(\w*)": r"imejl\1",
}
# Słownik bazowy też bez rozróżniania wielkości liter (np. "Hook" na początku zdania),
# poza skrótami, bo "ci" to zwykłe polskie słowo.
BASE = {k if k.replace("\\b", "").replace(" ", "").isupper() else f"(?i){k}": v
        for k, v in audio.LEXICON_PL.items()}
audio.LEXICON_PL = {**{rf"(?i)\b{k}\b": v for k, v in LEXICON.items()}, **BASE}

if __name__ == "__main__":
    audio.main()
