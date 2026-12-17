"""Pregnancy diary analysis: averages, trend, peak week, gentle flags."""
from __future__ import annotations

DEMO_ENTRIES = [
    {"week": 20, "intensity": 3, "mood": 7, "sleep_hours": 7.5},
    {"week": 21, "intensity": 4, "mood": 7, "sleep_hours": 7.0},
    {"week": 22, "intensity": 6, "mood": 6, "sleep_hours": 6.5},
    {"week": 23, "intensity": 5, "mood": 8, "sleep_hours": 7.5},
    {"week": 24, "intensity": 4, "mood": 8, "sleep_hours": 8.0},
    {"week": 25, "intensity": 3, "mood": 8, "sleep_hours": 8.0},
]


def _num(entry, key, lo, hi):
    v = entry.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not (lo <= v <= hi):
        raise ValueError(f"{key} must be {lo}-{hi}")
    return float(v)


def analyze(entries):
    if not isinstance(entries, list) or not entries:
        raise ValueError("entries must be a non-empty list")
    clean = []
    for e in entries:
        if not isinstance(e, dict):
            raise ValueError("each entry must be an object")
        week = _num(e, "week", 1, 42)
        if week != int(week):
            raise ValueError("week must be an integer 1-42")
        clean.append({
            "week": int(week),
            "intensity": _num(e, "intensity", 0, 10),
            "mood": _num(e, "mood", 0, 10),
            "sleep_hours": _num(e, "sleep_hours", 0, 16),
        })
    clean.sort(key=lambda e: e["week"])
    n = len(clean)
    avg = lambda key: round(sum(e[key] for e in clean) / n, 1)
    half = max(1, n // 2)
    first = sum(e["intensity"] for e in clean[:half]) / half
    last = sum(e["intensity"] for e in clean[-half:]) / half
    trend = round(last - first, 1)
    peak = max(clean, key=lambda e: e["intensity"])
    flags = []
    if peak["intensity"] >= 8:
        flags.append("high")
    if trend >= 1.5:
        flags.append("rising")
    if avg("sleep_hours") < 6:
        flags.append("sleep")
    return {
        "count": n,
        "avg_intensity": avg("intensity"),
        "avg_mood": avg("mood"),
        "avg_sleep_hours": avg("sleep_hours"),
        "trend": trend,
        "peak_week": peak["week"],
        "peak_intensity": peak["intensity"],
        "flags": flags,
        "entries": clean,
    }


def demo():
    return analyze([dict(e) for e in DEMO_ENTRIES])


def demo_text(lang="en"):
    title = {"en": "Pregnancy Diary", "pt": "Diário de Gestantes", "es": "Diario de Embarazo"}.get(lang, "Pregnancy Diary")
    d = demo()
    lines = [f"ARA 1162 — {title} (demo, 2026-12-17)"]
    for e in d["entries"]:
        lines.append(f"- week {e['week']}  intensity {e['intensity']:g}  mood {e['mood']:g}  sleep {e['sleep_hours']:g}h")
    lines.append(f"avg intensity {d['avg_intensity']} · avg mood {d['avg_mood']} · avg sleep {d['avg_sleep_hours']}h · "
                 f"trend {d['trend']:+} · peak week {d['peak_week']}")
    return "\n".join(lines) + "\n"


def chart_svg():
    d = demo()
    bars = []
    for i, e in enumerate(d["entries"]):
        h = e["intensity"] / 10 * 220
        x = 80 + i * 100
        y = 290 - h
        fill = "#fb7185" if e["week"] == d["peak_week"] else "#f9a8d4"
        bars.append(f'<rect x="{x}" y="{y:.1f}" width="62" height="{h:.1f}" rx="14" fill="{fill}"/>')
        bars.append(f'<text x="{x + 31}" y="{y - 10:.1f}" fill="#fff" font-size="16" text-anchor="middle">{e["intensity"]:g}</text>')
        bars.append(f'<text x="{x + 31}" y="320" fill="#fbcfe8" font-size="14" text-anchor="middle">w{e["week"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 350">'
            '<rect width="720" height="350" rx="24" fill="#1c0a12"/>'
            '<text x="36" y="44" fill="#fff" font-family="sans-serif" font-size="24" font-weight="700">ARA 1162 · Pregnancy Diary</text>'
            '<text x="36" y="72" fill="#f9a8d4" font-family="sans-serif" font-size="15">symptom intensity by week, demo (0-10)</text>'
            + "".join(bars) + "</svg>\n")
