#!/usr/bin/env python3
"""Build the video recording guide: what to show, what to do, and what to say, slide by slide.

Inputs:  slides/harness_short_story.pdf, slides/speaker_notes.json, video/shot_list.json
Outputs: video/thumbs/slide-NN.jpg, video/recording_guide.html (open in a browser while
         recording), video/RECORDING_GUIDE.md (same content, readable on GitHub)

Usage:   python3 tools/build_recording_guide.py
Needs:   pdftoppm (poppler) on the PATH.
"""
from __future__ import annotations

import html
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "slides" / "harness_short_story.pdf"
NOTES = ROOT / "slides" / "speaker_notes.json"
SHOTS = ROOT / "video" / "shot_list.json"
THUMBS = ROOT / "video" / "thumbs"
OUT_HTML = ROOT / "video" / "recording_guide.html"
OUT_MD = ROOT / "video" / "RECORDING_GUIDE.md"
WPM = 135          # relaxed presenting pace
PAUSE = 4          # seconds per slide change
REPO = "https://github.com/nitishsjsucs/agent-harness-engineering-survey"

SETUP = [
    "Open <code>slides/harness_short_story.pptx</code> in PowerPoint or Keynote and start the slideshow in <b>Presenter View</b>, so your notes show on the laptop and the slides fill the other screen.",
    "If you only have one screen, put this guide on a phone or tablet instead (copy the file over, or open the GitHub copy of <code>video/RECORDING_GUIDE.md</code>).",
    "<b>Zoom:</b> start a meeting with only yourself and share the screen showing the slideshow. Under Settings → Recording, turn on <i>Record video during screen sharing</i> and turn off <i>Place video next to the shared screen</i>, so the slides stay full size. Then use Record → Record on this computer.",
    "Turn on your camera if you want a small face bubble. The brief does not require it, but it makes the video feel like a presentation.",
    "Do a 10-second mic test and play it back. Close notifications (Do Not Disturb) and quit apps that might pop up.",
    "Pace: about 135 words a minute. If you are near <b>8:20 when slide 14 starts</b>, you are on track for roughly 17–18 minutes.",
    "Must be at least 15:00 for YouTube. If you finish early, add the optional repo tour at the end (about 40 seconds).",
]
AFTER = [
    "Shrink the file for GitHub: <code>bash tools/compress_video.sh ~/path/to/recording.mp4</code>. It writes <code>video/short_story_presentation.mp4</code> and warns you if the video is under 15 minutes or the file is over 95 MB.",
    "Upload the full-quality recording to YouTube (Public or Unlisted), with the four arXiv links and the GitHub URL in the description.",
    "Put the link into the repo: <code>python3 tools/update_links.py --youtube https://youtu.be/&lt;id&gt;</code>, then commit and push.",
]


def mmss(seconds: float) -> str:
    seconds = int(round(seconds))
    return f"{seconds // 60}:{seconds % 60:02d}"


def render_thumbs(n: int) -> None:
    THUMBS.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=82", "-scale-to-x", "960", "-scale-to-y", "-1",
                        str(PDF), f"{tmp}/s"], check=True)
        files = sorted(Path(tmp).glob("s-*.jpg"))
        if len(files) != n:
            raise SystemExit(f"PDF has {len(files)} pages but there are {n} slides of notes; rebuild the PDF first")
        for i, f in enumerate(files, 1):
            (THUMBS / f"slide-{i:02d}.jpg").write_bytes(f.read_bytes())


def main() -> None:
    notes = json.loads(NOTES.read_text(encoding="utf-8"))
    shots = json.loads(SHOTS.read_text(encoding="utf-8"))
    slides, tour = shots["slides"], shots["repo_tour"]
    if len(slides) != len(notes):
        raise SystemExit(f"{len(slides)} shot-list entries but {len(notes)} slides of notes")
    render_thumbs(len(notes))

    rows, t = [], 0.0
    for i, (say, shot) in enumerate(zip(notes, slides), 1):
        words = len(say.split())
        secs = words / WPM * 60 + PAUSE
        rows.append(dict(n=i, start=t, secs=secs, words=words, say=say, **shot))
        t += secs
    total = t
    tour_secs = len(tour["say"].split()) / WPM * 60 + 10

    # ------------------------------------------------------------------ HTML
    cards = []
    section = None
    for r in rows:
        if r["section"] != section:
            section = r["section"]
            cards.append(f'<h2 class="section">{html.escape(section)}</h2>')
        do = "".join(f"<li>{html.escape(d)}</li>" for d in r["do"])
        cards.append(f"""
<article class="card" id="s{r['n']}" data-n="{r['n']}">
  <div class="thumb"><img src="thumbs/slide-{r['n']:02d}.jpg" alt="Slide {r['n']}" loading="lazy"></div>
  <div class="body">
    <div class="meta"><span class="num">Slide {r['n']}</span><span class="time">{mmss(r['start'])} → {mmss(r['start'] + r['secs'])}</span><span class="dur">{mmss(r['secs'])}</span></div>
    <div class="label">On screen</div><p class="show">{html.escape(r['show'])}</p>
    <div class="label">Do</div><ul class="do">{do}</ul>
    <div class="label">Say</div><p class="say">{html.escape(r['say'])}</p>
  </div>
</article>""")
    tour_do = "".join(f"<li>{html.escape(d)}</li>" for d in tour["do"])
    cards.append(f"""
<h2 class="section">Optional: repo tour (after slide 27)</h2>
<article class="card tour" id="tour">
  <div class="thumb tourbox"><span>Switch to the browser</span><a href="{REPO}">{REPO.replace('https://', '')}</a></div>
  <div class="body">
    <div class="meta"><span class="num">Repo tour</span><span class="time">{mmss(total)} → {mmss(total + tour_secs)}</span><span class="dur">{mmss(tour_secs)}</span></div>
    <div class="label">On screen</div><p class="show">{html.escape(tour['show'])}</p>
    <div class="label">Do</div><ul class="do">{tour_do}</ul>
    <div class="label">Say</div><p class="say">{html.escape(tour['say'])}</p>
  </div>
</article>""")

    setup = "".join(f"<li>{s}</li>" for s in SETUP)
    after = "".join(f"<li>{s}</li>" for s in AFTER)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recording guide</title>
<style>
:root {{
  --bg: #ffffff; --surface: #f6f6f4; --ink: #111827; --ink2: #4b5563; --ink3: #8a8985;
  --line: #e5e7eb; --accent: #2a78d6; --accent-soft: #eaf2fc; --say-bg: #fffdf5; --hi: #fdefe9;
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --bg: #14161a; --surface: #1d2026; --ink: #f0efec; --ink2: #c3c2b7; --ink3: #8f8e88;
    --line: #2c3038; --accent: #5b9cec; --accent-soft: #1c2b40; --say-bg: #1b1d22; --hi: #3a2a22;
  }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font: 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif; }}
header {{ position: sticky; top: 0; z-index: 5; background: var(--bg); border-bottom: 1px solid var(--line); }}
.bar {{ max-width: 1240px; margin: 0 auto; padding: 12px 16px; display: flex; gap: 16px; align-items: center; flex-wrap: wrap; }}
.bar h1 {{ font-size: 18px; margin: 0; }}
.stats {{ color: var(--ink2); font-size: 14px; }}
.stats b {{ color: var(--ink); }}
.spacer {{ flex: 1; }}
button {{ font: inherit; font-size: 14px; padding: 6px 12px; border-radius: 8px; border: 1px solid var(--line); background: var(--surface); color: var(--ink); cursor: pointer; }}
button[aria-pressed="true"] {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
main {{ max-width: 1240px; margin: 0 auto; padding: 8px 16px 80px; }}
.intro {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 16px 0 8px; }}
.box {{ background: var(--surface); border-radius: 12px; padding: 14px 18px; }}
.box h3 {{ margin: 0 0 6px; font-size: 15px; text-transform: uppercase; letter-spacing: .04em; color: var(--ink2); }}
.box ol {{ margin: 0; padding-left: 20px; }}
.box li {{ margin: 6px 0; font-size: 15px; }}
code {{ font-family: ui-monospace, Menlo, Consolas, monospace; font-size: .9em; background: var(--accent-soft); padding: 1px 5px; border-radius: 4px; }}
h2.section {{ font-size: 13px; text-transform: uppercase; letter-spacing: .08em; color: var(--accent); margin: 28px 0 8px; font-family: ui-monospace, Menlo, monospace; }}
.card {{ display: grid; grid-template-columns: minmax(280px, 430px) 1fr; gap: 20px; padding: 16px; border: 1px solid var(--line); border-radius: 14px; margin-bottom: 14px; scroll-margin-top: 130px; }}
.card.current {{ border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }}
.thumb img {{ width: 100%; border-radius: 8px; border: 1px solid var(--line); display: block; }}
.tourbox {{ display: flex; flex-direction: column; justify-content: center; gap: 8px; background: var(--surface); border-radius: 8px; padding: 18px; min-height: 160px; color: var(--ink2); }}
.tourbox a {{ color: var(--accent); word-break: break-all; }}
.meta {{ display: flex; gap: 10px; align-items: baseline; margin-bottom: 6px; flex-wrap: wrap; }}
.num {{ font-weight: 700; font-size: 17px; }}
.time {{ font-family: ui-monospace, Menlo, monospace; color: var(--ink2); font-size: 14px; }}
.dur {{ font-size: 12px; background: var(--accent-soft); color: var(--accent); padding: 2px 8px; border-radius: 999px; }}
.label {{ font-size: 11px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: var(--ink3); margin-top: 8px; }}
.show {{ margin: 2px 0 0; color: var(--ink2); }}
.do {{ margin: 4px 0 0; padding-left: 20px; }}
.do li {{ margin: 2px 0; }}
.say {{ margin: 4px 0 0; background: var(--say-bg); border-left: 3px solid var(--accent); padding: 10px 14px; border-radius: 6px; font-size: 18px; line-height: 1.65; }}
body.prompter .thumb, body.prompter .show, body.prompter .do, body.prompter .label, body.prompter .intro {{ display: none; }}
body.prompter .card {{ grid-template-columns: 1fr; }}
body.prompter .say {{ font-size: 28px; line-height: 1.6; border-left-width: 4px; }}
footer {{ color: var(--ink3); font-size: 13px; margin-top: 24px; }}
@media (max-width: 760px) {{
  .intro {{ grid-template-columns: 1fr; }}
  .card {{ grid-template-columns: 1fr; }}
  .say {{ font-size: 17px; }}
}}
</style>
</head>
<body>
<header><div class="bar">
  <h1>Recording guide · The Harness Is Half the Agent</h1>
  <span class="stats"><b>{len(rows)}</b> slides · about <b>{mmss(total)}</b> at {WPM} wpm · + optional repo tour {mmss(tour_secs)}</span>
  <span class="spacer"></span>
  <button id="prompter" aria-pressed="false" title="Hide pictures and cues, show only the words, in large type (T)">Teleprompter</button>
  <button id="prev" title="Previous slide (←, K)">← Prev</button>
  <button id="next" title="Next slide (→, J, Space)">Next →</button>
</div></header>
<main>
  <div class="intro">
    <section class="box"><h3>Before you hit record</h3><ol>{setup}</ol></section>
    <section class="box"><h3>After recording</h3><ol>{after}</ol></section>
  </div>
  {''.join(cards)}
  <footer>Generated by <code>tools/build_recording_guide.py</code> from <code>slides/speaker_notes.json</code> and <code>video/shot_list.json</code>. The words match the speaker notes inside the .pptx.</footer>
</main>
<script>
const cards = [...document.querySelectorAll('.card')];
let cur = -1;
function go(i) {{
  if (!cards.length) return;
  cur = Math.max(0, Math.min(cards.length - 1, i));
  cards.forEach((c, k) => c.classList.toggle('current', k === cur));
  cards[cur].scrollIntoView({{behavior: 'smooth', block: 'start'}});
}}
document.getElementById('next').onclick = () => go(cur + 1);
document.getElementById('prev').onclick = () => go(cur - 1);
const pb = document.getElementById('prompter');
pb.onclick = () => {{
  const on = document.body.classList.toggle('prompter');
  pb.setAttribute('aria-pressed', on);
  if (cur >= 0) cards[cur].scrollIntoView({{block: 'start'}});
}};
document.addEventListener('keydown', e => {{
  if (e.target.closest('input, textarea')) return;
  if (['ArrowRight', 'j', ' '].includes(e.key)) {{ e.preventDefault(); go(cur + 1); }}
  if (['ArrowLeft', 'k'].includes(e.key)) {{ e.preventDefault(); go(cur - 1); }}
  if (e.key === 't') pb.click();
}});
</script>
</body>
</html>
"""
    OUT_HTML.write_text(page, encoding="utf-8")

    # ------------------------------------------------------------------ Markdown
    strip = lambda s: s.replace("<b>", "**").replace("</b>", "**").replace("<i>", "*").replace("</i>", "*") \
        .replace("<code>", "`").replace("</code>", "`").replace("&lt;", "<").replace("&gt;", ">")
    md = [
        "# Recording guide: The Harness Is Half the Agent", "",
        f"What to show, what to do and what to say for each of the {len(rows)} slides. "
        f"The talk runs about **{mmss(total)}** at {WPM} words per minute, plus an optional {mmss(tour_secs)} repo tour. "
        "For a nicer view with a teleprompter mode, open [`recording_guide.html`](recording_guide.html) in a browser after cloning the repo.", "",
        "## Before you hit record", "", *[f"{i}. {strip(s)}" for i, s in enumerate(SETUP, 1)], "",
        "## After recording", "", *[f"{i}. {strip(s)}" for i, s in enumerate(AFTER, 1)], "",
        "## At a glance", "", "| Slide | Starts | Length | On screen |", "|---|---|---|---|",
        *[f"| {r['n']} | {mmss(r['start'])} | {mmss(r['secs'])} | {r['show']} |" for r in rows],
        f"| tour | {mmss(total)} | {mmss(tour_secs)} | {tour['show']} |", "", "---", "",
    ]
    for r in rows:
        md += [f"## Slide {r['n']} · {mmss(r['start'])}–{mmss(r['start'] + r['secs'])} · {r['section']}", "",
               f'<img src="thumbs/slide-{r["n"]:02d}.jpg" alt="Slide {r["n"]}" width="480">', "",
               f"**On screen:** {r['show']}", "", "**Do:**", "", *[f"- {d}" for d in r["do"]], "",
               "**Say:**", "", f"> {r['say']}", ""]
    md += [f"## Optional repo tour · {mmss(total)}–{mmss(total + tour_secs)}", "",
           f"**On screen:** {tour['show']}", "", "**Do:**", "", *[f"- {d}" for d in tour["do"]], "",
           "**Say:**", "", f"> {tour['say']}", ""]
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    print(f"wrote {OUT_HTML.relative_to(ROOT)}, {OUT_MD.relative_to(ROOT)} and {len(rows)} thumbnails; "
          f"talk {mmss(total)} (+ tour {mmss(tour_secs)})")


if __name__ == "__main__":
    main()
