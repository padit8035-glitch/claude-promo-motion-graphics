# Claude — Concept Promo (Motion Graphics Study)

![Preview](preview/preview.gif)

A 38.5-second, 1920×1080, **60fps** motion-graphics promo for Claude — built
entirely as **HTML/CSS + GSAP** and rendered to MP4 with
[HyperFrames](https://github.com/heygen-com/hyperframes). No After Effects, no
video editor timeline: every frame is code.

> **Unofficial concept work.** This is a fan-made motion-graphics study, not
> affiliated with or endorsed by Anthropic. "Claude" and the Claude spark logo
> are trademarks of Anthropic; the logo asset in this repo was sourced from
> Anthropic's own CDN for this study (see [Disclaimer](#disclaimer)).

▶️ **Watch:** [`preview/claude-promo-preview-720p.mp4`](preview/claude-promo-preview-720p.mp4)
(720p, 2.4 MB — the 1080p master is 26 MB and belongs in a GitHub Release, not git)

## Preview

| Opening | Model picker |
|---|---|
| ![Opening](preview/01-opening.jpg) | ![Model picker](preview/02-model-picker.jpg) |
| **Three models. One standard.** | **Claude Code** |
| ![Models](preview/03-models.jpg) | ![Claude Code](preview/04-claude-code.jpg) |
| **Artifacts** | **Closing** |
| ![Artifacts](preview/05-artifacts.jpg) | ![Closing](preview/06-closing.jpg) |

## What it is

An original concept spot — *"The AI for people who build."* — walking through
the Claude product surface in eight beats: logo lockup → chat with a working
model-picker dropdown (Opus 5.6 / Sonnet 5.6 / Haiku 5.5) → model lineup cards
→ Claude Code window → Artifacts dashboard → long-document summary → reasoning
path → closing lockup. The chat UI, Artifacts panel and code window are
faithful recreations built in HTML/CSS, not screenshots.

## Techniques

- **Deterministic code-rendered video** — one paused GSAP timeline drives the
  whole composition; HyperFrames seeks it frame-by-frame in headless Chrome
  and encodes with ffmpeg. Re-rendering produces the same video every time.
- **60fps + 180° motion blur** — the single biggest smoothness win over a
  30fps frame renderer.
- **Beat-grid timing** — music synthesized at 120bpm; every scene cut lands on
  a beat, whoosh SFX start ~0.28s before each cut.
- **Easing vocabulary, never linear** — `expo.out` arrivals, `back.out`
  overshoot pops, `elastic.out` badges, `power4.inOut` transitions; entrances
  are never repeated and exits overlap the next entrance (no hard cuts).
- **Kinetic type** — per-letter hero reveals with de-blur, per-word headline
  staggers, serif italic accents (Newsreader) against Inter UI text.
- **Computed alignment, not eyeballed offsets** — a strict 1640px layout grid
  (140×84 safe margins, every row's widths + gaps sum to the grid); the orange
  code-highlight bar takes its height/position from the actual code line's
  `offsetHeight`/`offsetTop`; cursor targets are measured through the
  `offsetParent` chain.
- **Snapshot QC gate** — before the final render, every scene is snapshotted
  at start/middle/end plus transition midpoints (~28 frames), inspected as
  contact sheets, and fixed over multiple rounds. This caught a misplaced
  highlight bar, an off-center badge, card overflow and a mis-anchored
  dropdown in earlier drafts.
- **Synthesized audio** — `music2.py` generates the full bed with numpy (warm
  pads, pluck arpeggio, soft kick/hat, whooshes, pops). No audio assets.

## How it was made (AI workflow)

Directed by [Arya Ardytia Putra](https://github.com/padit8035-glitch) and built
with an AI-agent workflow: Arya set the brief, supplied the tool candidates,
and gave the creative feedback that drove v2 ("placement misses, use real
Claude elements, show the 3 latest models, professional fonts"). The agent
researched and evaluated seven video tools, installed and rendered with
HyperFrames, applied motion techniques studied from
[motion-content-shorts](https://github.com/zallxz/motion-content-shorts) and a
Remotion skill reference, ran the snapshot QC loop, and distilled the process
into a reusable motion-graphics skill so the next product video starts from
this standard. Copy, layout, animation and music are original.

## Render it yourself

Requirements: Node ≥ 22.19, ffmpeg, Python 3 + numpy (music only).

```bash
npm install            # hyperframes + gsap (project-local)
npx hyperframes browser ensure   # downloads chrome-headless-shell (~290MB)
npm run lint           # composition lint — fix everything before rendering
npm run snapshot       # QC stills at each scene's settle moment
npm run render         # 1920×1080, 60fps, motion blur → render.mp4
python3 music2.py      # regenerate app2/assets/music.wav (only if music changes)
```

Render takes ~13 minutes on a small VM (2,310 frames, software GPU); motion
blur is the expensive part. Pitfalls hit on the original machine, in case your
render refuses to start:

- `/tmp` was a 512MB tmpfs → point `TMPDIR` at a project folder.
- A group-writable `~/.cache` made HyperFrames refuse its Chrome install →
  set `HYPERFRAMES_CACHE_DIR` (and its parents) to a private directory.
- Fonts must be local `@font-face` files; GSAP is shipped locally for
  determinism instead of a CDN.

## Project structure

```
app2/
  index.html          # the whole composition: layout, copy, GSAP timeline
  hyperframes.json    # HyperFrames project config
  assets/
    brand/            # Claude spark logo (see Disclaimer) + ivory variant
    fonts/            # Inter, Newsreader, JetBrains Mono (Google Fonts, OFL)
    gsap.min.js       # GSAP 3.14.2, local copy
    music.wav         # synthesized score (regenerate with music2.py)
music2.py             # numpy music/SFX synth, 120bpm beat grid
preview/              # GIF, 720p preview MP4, selected stills
package.json          # hyperframes 0.10.75, gsap 3.14.2
```

## Credits & tools

- [HyperFrames](https://github.com/heygen-com/hyperframes) (HeyGen) — HTML→MP4 renderer
- [GSAP](https://gsap.com) — animation timeline
- Fonts: [Inter](https://rsms.me/inter/), [Newsreader](https://fonts.google.com/specimen/Newsreader),
  [JetBrains Mono](https://www.jetbrains.com/lp/mono/) via Google Fonts (SIL OFL)
- Motion references studied: motion-content-shorts, a Remotion agent-skill
  reference, stickman-story

## License

Original code, copy and music in this repo: [MIT](LICENSE).
**Exclusions:** the Claude name and spark logo (`app2/assets/brand/`) are
Anthropic trademarks and are **not** covered by the MIT license; the bundled
fonts remain under the SIL Open Font License; GSAP remains under its own
license.

## Disclaimer

Unofficial fan/concept work for portfolio and study purposes. Not affiliated
with, sponsored, or endorsed by Anthropic. Claude is a trademark of Anthropic.
The spark logo asset was fetched from Anthropic's asset CDN
(`assets-proxy.anthropic.com`, the claude.ai favicon asset) and is included
only so the study renders as designed — do not reuse it commercially. Model
names, roles and prices shown reflect Anthropic's lineup as of December 2026
and may change.
