"""Audiobook z rozdziałów e-booka (rozdzialy/*.md).

Silniki (oba darmowe):
  edge   – głosy neuronowe Microsoft przez edge-tts (chmura, wymaga internetu)
  xtts   – XTTS-v2 lokalnie na GPU (uruchamiaj interpreterem z .venv_tts)

Przykłady:
  python make_audiobook.py --engine edge --voice pl-PL-MarekNeural
  .venv_tts/Scripts/python make_audiobook.py --engine xtts --speaker "Damien Black"
  python make_audiobook.py --engine edge --only 01         # jeden rozdział

Wynik w audiobook/<nazwa>/:
  NN_<rozdzial>.mp3   – rozdziały: mono 44,1 kHz, 128 kb/s, głośność -18 LUFS, tagi ID3 + okładka
  <nazwa>.m4b         – cała książka z rozdziałami (znaczniki rozdziałów, okładka)
Syntezowane fragmenty są cache'owane (audiobook/_cache), więc przerwany przebieg można wznowić.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from build_ebook import TITLE, parse  # noqa: E402

SRC = HERE / "rozdzialy"
OUT = HERE / "audiobook"
CACHE = OUT / "_cache"
SR = 44100

# Napisy na okładce i w tagach (ebook/make_audiobook.py podmienia je dla Foundations).
LEVEL = "Professional"
CODE = "CCDV-P"

# Pauzy (sekundy) po bloku danego typu – nadają rytm jak u lektora.
# Cisza po bloku i cisza przed nagłówkiem. Przed nagłówkiem jest dłuższa niż po nim, żeby
# nagłówek otwierał nowy temat, a nie brzmiał jak koniec poprzedniego akapitu.
PAUSE = {"h1": 1.6, "h2": 0.9, "h3": 0.8, "p": 0.6}
PAUSE_BEFORE = {"h2": 2.2, "h3": 1.8}
HEAD, TAIL = 0.8, 2.5

# Wymowa angielskich terminów dla polskich głosów (pl-PL-*). Głosy wielojęzyczne i XTTS
# z językiem "pl" też z tego korzystają; wyłącz przez --no-lexicon. Klucz to regex.
# Kolejność haseł nie ma znaczenia (dłuższe działają pierwsze), a wielkość liter liczy się
# tylko w skrótach pisanych wersalikami, bo "ci" to zwykłe polskie słowo.
LEXICON_PL = {
    r"\bClaude Code\b": "Klod Kołd",
    r"\bCLAUDE\b": "Klod",
    r"\bClaude\b": "Klod",
    r"\bAnthropic\b": "Antropik",
    r"\bprompt caching\b": "prompt keszing",
    r"\bcache\b": "kesz",
    r"\bworkspace'?(\w*)": r"łorkspejs\1",
    r"\bworkflow\b": "łorkfloł",
    r"\bworkflow(\w+)": r"łorkflow\1",
    r"\bworkspaces\b": "łorkspejsys",
    r"\bworktree\b": "łorktri",
    r"\brate limit\b": "rejt limit",
    r"\bretry after\b": "ritraj after",
    r"\beffort\b": "efort",
    r"\bthinking\b": "tinking",
    r"\bhook(\w*)": r"huk\1",
    r"\bskill(\w*)": r"skil\1",
    r"\bstreaming(\w*)": r"striming\1",
    r"\bstreamuj(\w*)": r"strimuj\1",
    r"\bshadow traffic\b": "szadoł trafik",
    r"\bMessage Batches API\b": "Mesydż Baczys ej pi aj",
    r"\bcustom id\b": "kastom aj di",
    r"\btool use\b": "tul jus",
    r"\btool result\b": "tul rizalt",
    r"\btool search\b": "tul sercz",
    r"\bTool Runner\b": "Tul Raner",
    r"\btool choice\b": "tul czojs",
    r"\bfallbacks\b": "folbeks",
    r"\brefusal\b": "rifjuzal",
    r"\ballowed domains\b": "alałd domejns",
    r"\bblocked domains\b": "blokt domejns",
    r"\bmax uses\b": "maks jusys",
    r"\bpause turn\b": "poz tern",
    r"\bstop reason\b": "stop rizon",
    r"\busage\b": "jusydż",
    r"\btrace\b": "trejs",
    r"\bManaged Agents\b": "Menedżd Ejdżents",
    r"\bmanaged settings\b": "menedżd setings",
    r"\bpull request(\w*)": r"pul rikłest\1",
    r"\bheadless\b": "hedles",
    r"\bbypass permissions\b": "bajpas permiszyns",
    r"\baccept edits\b": "aksept edits",
    r"\bpre tool use\b": "pri tul jus",
    r"\bpost tool use\b": "połst tul jus",
    r"\buser prompt submit\b": "juzer prompt sabmit",
    r"\bsession start\b": "sesszyn start",
    r"\bsubagent stop\b": "subagent stop",
    r"\bNotification\b": "Notifikejszyn",
    r"\bSonnet\b": "Sonet",
    r"\bFable\b": "Fejbl",
    r"\bgrounding\b": "graunding",
    r"\brecall at k\b": "rikol at kej",
    r"\brecall\b": "rikol",
    r"\bOpenTelemetry\b": "ołpen telemetri",
    r"\bGitHub(\w*)": r"Githab\1",
    r"\bActions\b": "Akszyns",
    r"\bweb search\b": "łeb sercz",
    r"\bweb fetch\b": "łeb fecz",
    r"\bharness\b": "harnes",
    r"\bheld out\b": "held aut",
    r"\bfew shot\b": "fiu szot",
    r"\bgrader\b": "grejder",
    r"\bbaseline'?(\w*)": r"bejslajn\1",
    r"\bhead based\b": "hed bejst",
    r"\btail based\b": "tejl bejst",
    r"\bdashboard(\w*)": r"deszbord\1",
    r"\bcontext rot\b": "kontekst rot",
    r"\bcontext editing\b": "kontekst editing",
    r"\bprogressive disclosure\b": "progresiw disklołżer",
    r"\bmarketplace'?(\w*)": r"marketplejs\1",
    r"\bvault\b": "wolt",
    r"\bcircuit breaker\b": "serkit brejker",
    r"\bjitter(\w*)": r"dżiter\1",
    r"\bmultiplayer\b": "maltiplejer",
    r"\bblameless\b": "blejmles",
    r"\breplay\b": "riplej",
    r"\bFast mode\b": "fast mołd",
    r"\bfeature flag": "ficzer flag",
    r"\bfine tuning\b": "fajn tjuning",
    r"\bon call\b": "on kol",
    r"\bsmoke\b": "smołk",
    r"\bEscape\b": "Eskejp",
    r"\brewind\b": "riłajnd",
    r"\bclear\b": "klir",
    r"\bcompact\b": "kompakt",
    r"\bcanary\b": "kaneri",
    r"\bplugin(\w*)": r"plagin\1",
    r"\bsandbox(\w*)": r"sendboks\1",
    r"\bstrict\b": "strikt",
    r"\bschema\b": "skima",
    r"\beager input streaming\b": "iger input striming",
    r"\bcontext\b": "kontekst",
    r"\bSLO\b": "es el o",
    r"\bUTC\b": "u te ce",
    r"\bP1\b": "pe jeden",
    r"\bCI CD\b": "ce i ce de",
    r"\bCI\b": "ce i",
    r"\bRAG\b": "rag",
    r"\bTDD\b": "te de de",
    # skróty
    r"\bAPI\b": "ej pi aj",
    r"\bSDK\b": "es di kej",
    r"\bMCP\b": "em si pi",
    r"\bJSON\b": "dżejson",
    r"\bHTTP\b": "ha te te pe",
    r"\bAI\b": "ej aj",
    # nazwy własne
    r"\bClaude Certified Developer\b": "Klod Sertifajd Diweloper",
    r"\bProfessional\b": "Profeszynal",
    r"\bAgent SDK\b": "Ejdżent es di kej",
    r"\bModel Context Protocol\b": "Model Kontekst Protokol",
    r"\bMessage Batches\b": "Mesydż Baczys",
    r"\bCode Review\b": "Kołd Riwju",
    r"\bHaiku\b": "Hajku",
    r"\bCohena\b": "Kołena",
    # terminy
    r"\bselect two\b": "selekt tu",
    r"\brollback(\w*)": r"rolbek\1",
    r"\bcitations\b": "sajtejszyns",
    r"\bstructured outputs\b": "strakczerd autputs",
    r"\btail based sampling\b": "tejl bejst sampling",
    r"\breranking(\w*)": r"rirenking\1",
    r"\bprefill\b": "prifil",
    r"\bcount tokens\b": "kaunt tołkens",
    r"\borchestrator\b": "orkiestrejtor",
    r"\bspans\b": "spens",
    r"\bburn rate\b": "bern rejt",
    r"\bzero data retention\b": "ziro dejta ritenszyn",
    r"\bcost\b": "kost",
    r"\brubric\b": "rubrik",
    r"\ballow\b": "alał",
    r"\bdeny\b": "dinaj",
    r"\bworkload identity federation\b": "łorklołd ajdentiti federejszyn",
    r"\bprompt injection\b": "prompt indżekszyn",
    r"\btriage\b": "triaż",
    r"\bfeedback loop\b": "fidbek lup",
    r"\brouting(\w*)": r"ruting\1",
    r"\bprogrammatic tool calling\b": "programatik tul koling",
    r"\be-mail(\w*)": r"imejl\1",
    r"\bmail(\w*)": r"mejl\1",
}


def _literal(pat: str) -> str:
    """Sam tekst hasła, bez składni regexa."""
    return re.sub(r"\(\?i\)|\\[bw]|[^A-Za-z0-9 ]", "", pat).strip()


def apply_lexicon(text: str) -> str:
    # Najpierw dłuższe hasła, żeby "tool use" nie rozbiło "pre tool use".
    for pat, rep in sorted(LEXICON_PL.items(), key=lambda kv: -len(_literal(kv[0]))):
        text = re.sub(pat, rep, text, flags=0 if _literal(pat).isupper() else re.IGNORECASE)
    return text


def ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def run(args: list[str]) -> None:
    subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def split_for_tts(text: str, limit: int) -> list[str]:
    """Dzieli akapit na kawałki do `limit` znaków po granicach zdań (XTTS ma limit długości)."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks, cur = [], ""
    for s in sentences:
        while len(s) > limit:  # bardzo długie zdanie: tnij po przecinku
            cut = s.rfind(",", 0, limit)
            cut = cut if cut > 40 else limit
            chunks.append(s[:cut + 1].strip())
            s = s[cut + 1:].strip()
        if cur and len(cur) + 1 + len(s) > limit:
            chunks.append(cur)
            cur = s
        else:
            cur = f"{cur} {s}".strip()
    if cur:
        chunks.append(cur)
    return chunks


# ------------------------------------------------------------------ silniki

async def edge_synth(jobs: list[tuple[str, Path]], voice: str, rate: str) -> None:
    import edge_tts

    sem = asyncio.Semaphore(4)

    async def one(text: str, wav: Path) -> None:
        async with sem:
            mp3 = wav.with_suffix(".mp3")
            for attempt in range(5):
                try:
                    await edge_tts.Communicate(text, voice, rate=rate).save(str(mp3))
                    break
                except Exception as e:  # sieć / limit: ponów z odczekaniem
                    if attempt == 4:
                        raise
                    print(f"  ponawiam ({e.__class__.__name__})…", flush=True)
                    await asyncio.sleep(2 ** attempt)
            run(["-i", str(mp3), "-ac", "1", "-ar", str(SR), str(wav)])
            mp3.unlink()

    await asyncio.gather(*(one(t, w) for t, w in jobs))


def xtts_synth(jobs: list[tuple[str, Path]], speaker: str, speed: float) -> None:
    import numpy as np
    import soundfile as sf
    import torch
    from TTS.api import TTS

    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda" if torch.cuda.is_available() else "cpu")
    for i, (text, wav) in enumerate(jobs, 1):
        parts = []
        for chunk in split_for_tts(text, 220):
            audio = tts.tts(text=chunk, language="pl", speaker=speaker, speed=speed,
                            temperature=0.65, repetition_penalty=5.0)
            parts += [np.asarray(audio, dtype=np.float32), np.zeros(int(0.18 * 24000), dtype=np.float32)]
        tmp = wav.with_suffix(".24k.wav")
        sf.write(tmp, np.concatenate(parts[:-1]), 24000)
        run(["-i", str(tmp), "-ac", "1", "-ar", str(SR), str(wav)])
        tmp.unlink()
        print(f"  {i}/{len(jobs)}", flush=True)


# ------------------------------------------------------------------ składanie

def pause_between(kind: str, following: str | None) -> float:
    return max(PAUSE[kind], PAUSE_BEFORE.get(following, 0.0))


def silence(seconds: float) -> Path:
    path = CACHE / f"sil_{seconds:.2f}.wav"
    if not path.exists():
        run(["-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{seconds:.2f}", str(path)])
    return path


def make_cover(path: Path) -> Path:
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (1400, 1400), (24, 28, 38))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1400, 18], fill=(217, 119, 87))

    def font(size: int):
        for name in ("segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"):
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                pass
        return ImageFont.load_default()

    d.text((100, 380), "Claude Certified", font=font(110), fill=(240, 240, 240))
    d.text((100, 510), "Developer", font=font(110), fill=(240, 240, 240))
    d.text((100, 660), LEVEL, font=font(120), fill=(217, 119, 87))
    d.text((100, 900), f"Przygotowanie do egzaminu {CODE}", font=font(52), fill=(190, 190, 200))
    d.text((100, 980), "Audiobook", font=font(52), fill=(150, 150, 165))
    img.save(path, quality=92)
    return path


def tag_mp3(path: Path, title: str, track: int, total: int, narrator: str, cover: Path) -> None:
    from mutagen.id3 import APIC, COMM, ID3, TALB, TCON, TIT2, TPE1, TRCK

    tags = ID3()
    tags.add(TIT2(encoding=3, text=title))
    tags.add(TALB(encoding=3, text=TITLE))
    tags.add(TPE1(encoding=3, text=narrator))
    tags.add(TRCK(encoding=3, text=f"{track}/{total}"))
    tags.add(TCON(encoding=3, text="Audiobook"))
    tags.add(COMM(encoding=3, lang="pol", desc="", text=f"Materiał do nauki do egzaminu {CODE}"))
    tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=cover.read_bytes()))
    tags.save(path)


def duration(path: Path) -> float:
    import mutagen
    return mutagen.File(path).info.length


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", choices=["edge", "xtts"], default="edge")
    ap.add_argument("--voice", default="pl-PL-MarekNeural", help="głos edge-tts")
    ap.add_argument("--rate", default="-4%", help="tempo edge-tts, np. -4%% albo +0%%")
    ap.add_argument("--speaker", default="Damien Black", help="wbudowany głos XTTS-v2")
    ap.add_argument("--speed", type=float, default=1.0, help="tempo XTTS")
    ap.add_argument("--no-lexicon", action="store_true")
    ap.add_argument("--only", help="prefiks rozdziału, np. 01")
    ap.add_argument("--name", help="nazwa katalogu wyniku")
    a = ap.parse_args()

    voice_id = a.voice if a.engine == "edge" else f"xtts-{a.speaker}"
    narrator = a.voice.split("-")[2].replace("Neural", "") if a.engine == "edge" else a.speaker
    name = a.name or re.sub(r"[^\w-]+", "_", f"{a.engine}_{voice_id}")
    outdir = OUT / name
    outdir.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    cover = make_cover(OUT / "cover.jpg")

    files = sorted(SRC.glob("*.md"))
    if a.only:
        files = [f for f in files if f.stem.startswith(a.only)]

    # 1) wszystkie bloki do syntezy (z cache po treści + głosie)
    chapters, jobs = [], []
    for f in files:
        blocks = []
        for kind, text in parse(f.read_text(encoding="utf-8")):
            if kind != "p" and not text.endswith((".", "?", "!")):
                text += "."
            spoken = text if a.no_lexicon else apply_lexicon(text)
            key = hashlib.sha1(f"{a.engine}|{voice_id}|{a.rate}|{a.speed}|{spoken}".encode()).hexdigest()[:16]
            wav = CACHE / f"{key}.wav"
            if not wav.exists():
                jobs.append((spoken, wav))
            blocks.append((kind, text, wav))
        chapters.append((f.stem, blocks))
    print(f"{len(files)} rozdziałów, do syntezy: {len(jobs)} fragmentów", flush=True)

    if jobs:
        if a.engine == "edge":
            asyncio.run(edge_synth(jobs, a.voice, a.rate))
        else:
            xtts_synth(jobs, a.speaker, a.speed)

    # 2) rozdziały: pauzy + mastering (filtr dolnoprzepustowy szumu, kompresja, -18 LUFS)
    mp3s = []
    for n, (stem, blocks) in enumerate(chapters, 1):
        lst = outdir / f"{stem}.list.txt"
        lines = [silence(HEAD)]
        for i, (kind, _, wav) in enumerate(blocks):
            following = blocks[i + 1][0] if i + 1 < len(blocks) else None
            lines += [wav, silence(pause_between(kind, following))]
        lines.append(silence(TAIL))
        lst.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in lines), encoding="utf-8")
        mp3 = outdir / f"{stem}.mp3"
        run(["-f", "concat", "-safe", "0", "-i", str(lst),
             "-af", "highpass=f=70,acompressor=threshold=-21dB:ratio=2:attack=15:release=250,"
                    "loudnorm=I=-18:TP=-1.5:LRA=11",
             "-ar", str(SR), "-ac", "1", "-c:a", "libmp3lame", "-b:a", "128k", str(mp3)])
        lst.unlink()
        title = blocks[0][1].rstrip(".")
        tag_mp3(mp3, title, n, len(chapters), narrator, cover)
        mp3s.append((mp3, title))
        print(f"  {mp3.name}  {duration(mp3) / 60:.1f} min", flush=True)

    # 3) M4B z rozdziałami
    if not a.only:
        meta = [";FFMETADATA1", f"title={TITLE}", f"artist={narrator}", f"album={TITLE}", "genre=Audiobook"]
        t = 0.0
        for mp3, title in mp3s:
            d = duration(mp3)
            meta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(t * 1000)}", f"END={int((t + d) * 1000)}",
                     f"title={title}"]
            t += d
        mfile = outdir / "chapters.txt"
        mfile.write_text("\n".join(meta) + "\n", encoding="utf-8")
        lst = outdir / "all.list.txt"
        lst.write_text("".join(f"file '{m.resolve().as_posix()}'\n" for m, _ in mp3s), encoding="utf-8")
        m4b = outdir / f"{name}.m4b"
        run(["-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(mfile), "-i", str(cover),
             "-map", "0:a", "-map", "2:v", "-map_metadata", "1", "-map_chapters", "1",
             "-c:a", "aac", "-b:a", "96k", "-c:v", "mjpeg", "-disposition:v:0", "attached_pic",
             "-movflags", "+faststart", str(m4b)])
        lst.unlink()
        mfile.unlink()
        print(f"{m4b.name}: {t / 60:.0f} min, {len(mp3s)} rozdziałów", flush=True)
    (outdir / "info.json").write_text(json.dumps(vars(a), ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
