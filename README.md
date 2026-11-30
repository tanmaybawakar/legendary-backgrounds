# Legendary Backgrounds

Create landing-page hero artwork that fits your product, brand, and headline. Compare ideas with your
copy in place, then export responsive AVIF and WebP assets. Use the skill with a coding agent or run
the Python tools directly.

[Install](#install) · [Use with an agent](#use-with-an-agent) · [Render from the terminal](#render-from-the-terminal) · [Gallery](#gallery) · [Live demo](#live-demo)

![Three hero mockups titled Legendary backgrounds: a blue orbital rim, a green particle meadow, and a pastel prism ribbon](docs/legendary-backgrounds-examples.jpg)

The same headline over three included presets.
[Nova arc](legendary-backgrounds/presets/nova-arc.json) puts light below the copy.
[Particle meadow](legendary-backgrounds/presets/meadow-particles.json) creates depth with fine green points.
[Prism light](legendary-backgrounds/presets/prism-light.json) frames dark copy with a pastel sweep.
The contact sheet overlays the headline and button. Exported backgrounds are artwork only.

## Install

Requires Python 3.10+ with pip and venv. Procedural rendering runs locally and requires no AI account.

[Download the ZIP](https://github.com/tanmaybawakar/legendary-backgrounds/archive/refs/heads/main.zip)
and extract it, or clone the repo. The full download is around 1.7 GB, including original artwork.

```bash
git clone --depth 1 https://github.com/tanmaybawakar/legendary-backgrounds.git
cd legendary-backgrounds
python3 setup.py all
```

On Windows, run `py -3 setup.py all`. If Python reports that venv is missing on Debian or
Ubuntu, install `python3-venv`.

| Target | Setup argument | Skill directory |
| --- | --- | --- |
| Codex | `codex` | `~/.agents/skills/legendary-backgrounds/` |
| Claude Code | `claude` | `~/.claude/skills/legendary-backgrounds/` |
| Cursor | `cursor` | `~/.cursor/skills/legendary-backgrounds/` |
| Other agents that read `.agents/skills` | `agents` | `~/.agents/skills/legendary-backgrounds/` |

Replace `all` with one argument to install for a single agent. Setup creates a local `.venv`,
copies the skill and reference library, and writes a test render to
`.legendary-backgrounds/setup-preview.jpg`. Keep the checkout in place because the installed skill's
`PYTHON_PATH.txt` points to its interpreter. Back up any local edits to the installed skill before reinstalling.

## Use with an agent

Open your project in the agent and paste either prompt. Codex also accepts `$legendary-backgrounds`
and Claude Code accepts `/legendary-backgrounds`. Restart the agent if the skill is missing from its list.

**Explore three directions**

```text
Use legendary-backgrounds for this project's hero. Read the existing headline,
copy placement, and brand colors. Use a distinctive product behavior to inspire
three visual directions. Show them with the real headline and recommend one.
Wait for my selection before integrating.
```

**Start from a specific look**

```text
Use legendary-backgrounds with the Nova arc preset. Adapt the palette to this
project and keep the arc below the headline on desktop and mobile. Export AVIF
and WebP and integrate them into the existing hero. Preserve the copy and layout.
```

An agent without native skill discovery can follow the [skill instructions](legendary-backgrounds/SKILL.md)
directly if it can read the checkout and run Python. For illustrated, photographic, or pixel-art scenes,
use the [optional AI workflow](legendary-backgrounds/references/prompting.md). It requires a signed-in
Codex CLI with image generation available.

## Render from the terminal

Run from the repository root after setup. On Windows, replace `.venv/bin/python` with
`.venv\Scripts\python.exe`.

**Preview a preset**

```bash
.venv/bin/python legendary-backgrounds/scripts/render.py \
  legendary-backgrounds/presets/nova-arc.json \
  --preview nova-arc.jpg --size 1280x800
```

Add `--portrait` to inspect the mobile composition. To customize the artwork, copy a preset and
edit its palette, geometry, `text_zone`, or finishing effects. The [style catalogue](legendary-backgrounds/references/styles.md)
documents the available parameters.

**Export responsive files**

```bash
.venv/bin/python legendary-backgrounds/scripts/render.py \
  legendary-backgrounds/presets/nova-arc.json \
  --export public/backgrounds --masters .legendary-backgrounds/masters
```

Serve `public/backgrounds` from your site. It contains desktop and mobile AVIF/WebP sizes, a
JPEG poster, and the recipe. Keep the master PNGs and manifest in the working folder. In the
manifest, check `analysis.desktop` and `analysis.mobile` for text contrast in the configured
copy zones. If either reports `needs_scrim`, adjust the composition or apply a soft scrim and export again.

**Generate a component**

```bash
.venv/bin/python legendary-backgrounds/scripts/wire.py \
  .legendary-backgrounds/masters/nova-arc.manifest.json \
  --framework react --public-url /backgrounds \
  --component-dir src/components --live-dir src/lib
```

Set the directories and public URL to match your site. Use `--framework astro` for Astro or
`--framework html` for an HTML snippet. Add the generated background as the first child of the
positioned hero, then check copy readability and cropping at desktop and phone widths.
The optional WebGL layer respects reduced motion and pauses offscreen. Pass `--no-live`
for a static integration.

## Gallery

[See five featured illustrated backgrounds](docs/featured-backgrounds.png).

### 15 ready-to-render presets

Each preview has a matching JSON recipe in the [presets folder](legendary-backgrounds/presets/).

| | | |
| --- | --- | --- |
| **Nova arc**<br>![Violet-blue luminous horizon on black](legendary-backgrounds/templates/demo-stills/nova-arc.jpg) | **ASCII ember dome**<br>![Orange glowing dome with horizontal ASCII texture](legendary-backgrounds/templates/demo-stills/ember-dome-ascii.jpg) | **Violet sky dome**<br>![Pink-violet light pouring down from a curved rim](legendary-backgrounds/templates/demo-stills/violet-sky-dome.jpg) |
| **Prism bolt**<br>![Electric blue and golden zigzag light on black](legendary-backgrounds/templates/demo-stills/prism-bolt.jpg) | **Magenta ribbon**<br>![Single violet-pink luminous ribbon](legendary-backgrounds/templates/demo-stills/magenta-ribbon.jpg) | **Lavender hourglass**<br>![Lavender light pinched between two dark curves](legendary-backgrounds/templates/demo-stills/hourglass-lavender.jpg) |
| **Dusk dither**<br>![Gold and violet flowing aurora with dither texture](legendary-backgrounds/templates/demo-stills/dusk-dither.jpg) | **Peach halftone**<br>![Peach and purple liquid field printed through halftone dots](legendary-backgrounds/templates/demo-stills/peach-halftone.jpg) | **Acid thermal**<br>![Mint and lilac psychedelic thermal bands](legendary-backgrounds/templates/demo-stills/acid-thermal.jpg) |
| **Plasma edge**<br>![Orange and purple thermal contours floating on black](legendary-backgrounds/templates/demo-stills/plasma-edge.jpg) | **Particle meadow**<br>![Green point-cloud hills fading into darkness](legendary-backgrounds/templates/demo-stills/meadow-particles.jpg) | **Ember waves**<br>![Warm luminous waves above a purple dusk field](legendary-backgrounds/templates/demo-stills/ember-waves.jpg) |
| **Prism light**<br>![Thin holographic ribbon on an airy pale field](legendary-backgrounds/templates/demo-stills/prism-light.jpg) | **Rainbow arch**<br>![Rainbow arch framing a white center](legendary-backgrounds/templates/demo-stills/rainbow-arch.jpg) | **Sunset mesh**<br>![Grainy blue coral and violet mesh gradient](legendary-backgrounds/templates/demo-stills/sunset-mesh.jpg) |

Try: `Use legendary-backgrounds with the prism-bolt preset. Adapt it to my brand colors and keep the headline area dark.`

<details>
<summary><strong>Explore 9 more reference directions — painted worlds, pixel art, dunes, photography, and print</strong></summary>

These are curated references bundled with the skill, not generated preset outputs. Scene creation
uses the optional AI workflow; the references also guide composition, palette, and texture.

| | | |
| --- | --- | --- |
| **Painted coast**<br>![Warm painted sunset over a flower-lined coastline](legendary-backgrounds/assets/refs/painted-coast-sunset.jpg) | **Sea of clouds**<br>![Lone figure facing an epic mountain vista above clouds](legendary-backgrounds/assets/refs/painted-cliffs-sea-of-clouds-figure.jpg) | **Pixel valley**<br>![Retro pixel-art landscape with a winding river](legendary-backgrounds/assets/refs/pixel-valley-river.jpg) |
| **Blue dunes**<br>![Minimal sculptural dunes in icy blue duotone](legendary-backgrounds/assets/refs/dunes-duotone-blue.jpg) | **White-space cove**<br>![Turquoise cove beneath a large white headline area](legendary-backgrounds/assets/refs/cutout-cove-white.jpg) | **Midnight lake**<br>![Photographic mountain lake under a dark starry sky](legendary-backgrounds/assets/refs/photo-lake-dusk-mountains.jpg) |
| **Liquid print**<br>![Dithered peach and cyan liquid flow](legendary-backgrounds/assets/refs/dither-liquid-peach-blue.jpg) | **Prismatic glow**<br>![Soft spectral light streak against black](legendary-backgrounds/assets/refs/glow-bolt-prism.jpg) | **Pink and gold paint**<br>![Textured impasto brushstrokes in pink and gold](legendary-backgrounds/assets/refs/abstract-paint-pink-gold.jpg) |

Try: `Use legendary-backgrounds to explore a painted coast, a pixel valley, and blue duotone dunes. Use the bundled references and show a contact sheet before integrating anything.`

</details>

See the [full style catalogue](legendary-backgrounds/references/styles.md) for more directions and
finishing recipes, or [try the live demo locally](#live-demo) to explore animation.

## Live demo

From the repository root, run `python3 -m http.server 8000` and open
[the local demo](http://localhost:8000/legendary-backgrounds/templates/demo.html).
The demo includes 15 stills and requires no build step. Animation requires a WebGL-capable browser.

## Privacy and data flow

The procedural renderer, contact sheet, and project scanner run locally. Setup downloads Python
dependencies from the configured package index. The optional image helper sends its prompt and
supplied reference images to the configured AI service through the Codex CLI. Review those inputs
before using confidential project material.

## License

[MIT](LICENSE) · Copyright 2026 TANGENIX Pvt. Ltd. Keep the copyright and license notice with copies
or substantial portions of this project.
