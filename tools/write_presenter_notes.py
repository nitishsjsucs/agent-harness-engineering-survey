#!/usr/bin/env python3
"""Copy slides/presenter_notes.md into the speaker notes of the deck.

Each slide's notes get:
  * a timing line:      SLIDE 9 of 27 · 5:10 → 5:58 · about 48 s
  * stage directions:   lines starting with "[" in bold, e.g. [POINT] Orange 58.0% card.
  * the spoken words:   one sentence or phrase per paragraph, in larger type

It also regenerates slides/speaker_notes.json (spoken words only), which the talk
script and recording guide use for timing.

Usage (after `node slides/build_deck.js`):  python3 tools/write_presenter_notes.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "slides" / "presenter_notes.md"
DECK = ROOT / "slides" / "harness_short_story.pptx"
PLAIN = ROOT / "slides" / "speaker_notes.json"
WPM, PAUSE = 135, 4
# Explicit white: otherwise the notes inherit the deck theme's dark navy text colour,
# which presenter view renders as blue on its dark background.
NOTES_COLOR = RGBColor(0xFF, 0xFF, 0xFF)


def parse() -> list[list[str]]:
    blocks: dict[int, list[str]] = {}
    current = None
    for line in SRC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## Slide (\d+)\s*$", line)
        if m:
            current = int(m.group(1))
            blocks[current] = []
        elif current is not None and line.strip():
            blocks[current].append(line.strip())
    n = max(blocks)
    if sorted(blocks) != list(range(1, n + 1)):
        raise SystemExit(f"slide blocks must run 1..{n} without gaps")
    return [blocks[i] for i in range(1, n + 1)]


def mmss(s: float) -> str:
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def main() -> None:
    blocks = parse()
    spoken = [" ".join(l for l in b if not l.startswith("[")) for b in blocks]
    PLAIN.write_text(json.dumps(spoken, indent=1, ensure_ascii=False), encoding="utf-8")

    prs = Presentation(DECK)
    if len(prs.slides) != len(blocks):
        raise SystemExit(f"deck has {len(prs.slides)} slides but presenter_notes.md has {len(blocks)}")

    t = 0.0
    for i, (slide, lines, words) in enumerate(zip(prs.slides, blocks, spoken), 1):
        secs = len(words.split()) / WPM * 60 + PAUSE
        tf = slide.notes_slide.notes_text_frame
        tf.clear()
        head = tf.paragraphs[0]
        run = head.add_run()
        run.text = f"SLIDE {i} of {len(blocks)}  ·  {mmss(t)} → {mmss(t + secs)}  ·  about {round(secs)} s"
        run.font.bold, run.font.size = True, Pt(12)
        run.font.color.rgb = NOTES_COLOR
        head.space_after = Pt(8)
        for line in lines:
            p = tf.add_paragraph()
            r = p.add_run()
            r.text = line
            r.font.color.rgb = NOTES_COLOR
            if line.startswith("["):
                r.font.bold, r.font.size = True, Pt(13)
                p.space_after = Pt(2)
            else:
                r.font.size = Pt(18)
                p.space_after = Pt(6)
        t += secs
    prs.save(DECK)
    print(f"wrote notes for {len(blocks)} slides into {DECK.relative_to(ROOT)}; "
          f"{sum(len(s.split()) for s in spoken)} spoken words, about {mmss(t)}")


if __name__ == "__main__":
    main()
