#!/usr/bin/env python3
"""Standard SGK Tiếng Việt 1 (Kết nối tri thức — Bộ GD&ĐT) syllable & rime speller.

Zero-dependency standalone utility. Supports single syllables, rimes (--rime),
orthographic reduction rules (c/k/q, g/gh, ng/ngh, gi+i/iê -> giếng, qu+u...),
and outputs both pedagogical display strings and neutral TTS-ready phrasing.

Usage:
  python3 spell_vi.py giếng mướp cặp bò quạt quyển áo
  python3 spell_vi.py --rime ươp ong uyêt on
  python3 spell_vi.py --json giếng mướp
"""

from __future__ import annotations

import argparse
import json
import unicodedata

TONE_MAP: dict[str, tuple[str, str]] = {}
_TONE_GROUPS = [
    ("a", "á", "à", "ả", "ã", "ạ"),
    ("ă", "ắ", "ằ", "ẳ", "ẵ", "ặ"),
    ("â", "ấ", "ầ", "ẩ", "ẫ", "ậ"),
    ("e", "é", "è", "ẻ", "ẽ", "ẹ"),
    ("ê", "ế", "ề", "ể", "ễ", "ệ"),
    ("i", "í", "ì", "ỉ", "ĩ", "ị"),
    ("o", "ó", "ò", "ỏ", "õ", "ọ"),
    ("ô", "ố", "ồ", "ổ", "ỗ", "ộ"),
    ("ơ", "ớ", "ờ", "ở", "ỡ", "ợ"),
    ("u", "ú", "ù", "ủ", "ũ", "ụ"),
    ("ư", "ứ", "ừ", "ử", "ữ", "ự"),
    ("y", "ý", "ỳ", "ỷ", "ỹ", "ỵ"),
]
_TONE_NAMES = ["ngang", "sắc", "huyền", "hỏi", "ngã", "nặng"]
SAC_VOWEL: dict[str, str] = {}

for _row in _TONE_GROUPS:
    _base = _row[0]
    SAC_VOWEL[_base] = _row[1]
    for _idx, _ch in enumerate(_row):
        TONE_MAP[_ch] = (_base, _TONE_NAMES[_idx])

CONSONANT_PHONETICS: dict[str, str] = {
    "b": "bờ",
    "c": "cờ",
    "ch": "chờ",
    "d": "dờ",
    "đ": "đờ",
    "g": "gờ",
    "gh": "gờ",
    "gi": "giờ",
    "h": "hờ",
    "k": "ca",
    "kh": "khờ",
    "l": "lờ",
    "m": "mờ",
    "n": "nờ",
    "ng": "ngờ",
    "ngh": "ngờ",
    "nh": "nhờ",
    "p": "pờ",
    "ph": "phờ",
    "q": "cu",
    "qu": "quờ",
    "r": "rờ",
    "s": "sờ",
    "t": "tờ",
    "th": "thờ",
    "tr": "trờ",
    "v": "vờ",
    "x": "xờ",
}

COMPONENT_PHONETICS: dict[str, str] = {
    "a": "a",
    "ă": "á",
    "â": "ớ",
    "e": "e",
    "ê": "ê",
    "i": "i",
    "y": "i",
    "o": "o",
    "ô": "ô",
    "ơ": "ơ",
    "u": "u",
    "ư": "ư",
    "c": "cờ",
    "m": "mờ",
    "n": "nờ",
    "p": "pờ",
    "t": "tờ",
    "ch": "chờ",
    "ng": "ngờ",
    "nh": "nhờ",
}

CHECKED_ENDINGS = ("ch", "c", "p", "t")


def strip_tone(word: str) -> tuple[str, str]:
    tone = "ngang"
    out = []
    for ch in unicodedata.normalize("NFC", word.strip().lower()):
        if ch in TONE_MAP:
            base, t = TONE_MAP[ch]
            if t != "ngang":
                tone = t
            out.append(base)
        else:
            out.append(ch)
    return "".join(out), tone


def add_sac_to_checked_token(token: str) -> str:
    lower = token.strip().lower()
    if not lower.endswith(CHECKED_ENDINGS):
        return lower
    for dip, rep in [
        ("iê", "iế"),
        ("yê", "yế"),
        ("uô", "uố"),
        ("ươ", "ướ"),
        ("oă", "oắ"),
        ("uâ", "uấ"),
        ("oa", "oá"),
        ("oe", "oé"),
        ("uy", "uý"),
    ]:
        if dip in lower:
            return lower.replace(dip, rep, 1)
    chars = list(lower)
    for idx in range(len(chars) - 1, -1, -1):
        ch = chars[idx]
        if ch in SAC_VOWEL:
            if ch == "u" and idx > 0 and chars[idx - 1] == "q" and idx + 1 < len(chars) and chars[idx + 1] in SAC_VOWEL:
                continue
            chars[idx] = SAC_VOWEL[ch]
            return "".join(chars)
    return lower


def spell_rime(rime: str) -> dict:
    clean, _ = strip_tone(rime)
    tokens: list[str] = []
    i = 0
    while i < len(clean):
        pair = clean[i : i + 2]
        if pair in ("ch", "ng", "nh"):
            tokens.append(COMPONENT_PHONETICS[pair])
            i += 2
        else:
            ch = clean[i]
            tokens.append(COMPONENT_PHONETICS.get(ch, ch))
            i += 1
    spoken = add_sac_to_checked_token(clean)
    return {
        "rime": clean,
        "components": tokens,
        "spoken_rime": spoken,
        "display": f"{' - '.join(tokens)} - {spoken}",
        "tts": f"{' '.join(tokens)} {spoken}.",
    }


def split_syllable(word: str) -> tuple[str, str, str, str]:
    """Returns (onset_grapheme, rime_grapheme, toneless_base_syllable, tone)."""
    raw = unicodedata.normalize("NFC", word.strip().lower())
    base, tone = strip_tone(raw)

    # Orthographic rule: gi + i / iê... omits one 'i' (gì, gìn, giếng, giết, giếc, giềng)
    if base.startswith("gi"):
        rest = base[2:]
        if rest == "":
            return "gi", "i", "gi", tone
        if rest.startswith("ê") or rest in ("n", "m", "t", "c", "p", "ch", "nh"):
            return "gi", "i" + rest, base, tone
        return "gi", rest, base, tone

    # Orthographic rule: qu + u... (quê = qu + ê, quy = qu + uy, quyển = qu + uyên, quạt = qu + at)
    if base.startswith("qu"):
        rest = base[2:]
        if rest in ("y", "yên", "yêt", "yêu"):
            return "qu", "u" + rest, base, tone
        return "qu", rest, base, tone

    for tri in ("ngh",):
        if base.startswith(tri):
            return tri, base[len(tri) :], base, tone

    for di in ("ch", "gh", "kh", "ng", "nh", "ph", "th", "tr"):
        if base.startswith(di):
            return di, base[len(di) :], base, tone

    if base and base[0] in CONSONANT_PHONETICS:
        return base[0], base[1:], base, tone

    return "", base, base, tone


def spell_word(word: str) -> dict:
    raw = unicodedata.normalize("NFC", word.strip().lower())
    onset, rime, base_syllable, tone = split_syllable(raw)
    onset_say = CONSONANT_PHONETICS.get(onset, onset)

    rime_info = spell_rime(rime) if len(rime) >= 2 else None
    rime_spoken = rime_info["spoken_rime"] if rime_info else COMPONENT_PHONETICS.get(rime, rime)
    base_spoken = add_sac_to_checked_token(base_syllable)

    parts_display: list[str] = []
    tts_sentences: list[str] = []

    if rime_info:
        parts_display.append(rime_info["display"])
        tts_sentences.append(rime_info["tts"])

    if onset_say:
        if tone == "ngang":
            parts_display.append(f"{onset_say} - {rime_spoken} - {raw}")
            tts_sentences.append(f"{onset_say} {rime_spoken} {raw}.")
        else:
            parts_display.append(f"{onset_say} - {rime_spoken} - {base_spoken} - {tone} - {raw}")
            tts_sentences.append(f"{onset_say} {rime_spoken} {base_spoken}. {tone} {raw}.")
    else:
        if tone == "ngang":
            if not rime_info:
                parts_display.append(rime_spoken)
                tts_sentences.append(f"{rime_spoken}.")
        else:
            if not rime_info:
                parts_display.append(f"{base_spoken} - {tone} - {raw}")
                tts_sentences.append(f"{base_spoken}. {tone} {raw}.")
            else:
                parts_display.append(f"{tone} - {raw}")
                tts_sentences.append(f"{tone} {raw}.")

    return {
        "word": raw,
        "onset": onset or None,
        "onset_say": onset_say or None,
        "rime": rime,
        "tone": tone,
        "display": " / ".join(parts_display),
        "tts": " ".join(tts_sentences),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="SGK Tiếng Việt 1 syllable & rime speller")
    ap.add_argument("items", nargs="+", help="Vietnamese syllables (or rimes with --rime)")
    ap.add_argument("--rime", action="store_true", help="Treat inputs as rimes instead of full words")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args()

    results = [spell_rime(x) if args.rime else spell_word(x) for x in args.items]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for res in results:
            label = res.get("word") or res.get("rime")
            print(f"{label:10s} | {res['display']} | TTS: {res['tts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
