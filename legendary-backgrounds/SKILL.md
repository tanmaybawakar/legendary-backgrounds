---
name: legendary-backgrounds
description: Create brand-matched landing-page hero backgrounds, from textured procedural gradients to illustrated or photographic scenes. Use for hero art direction, visual options, responsive image exports, and optional live hero integration.
---

# Legendary Backgrounds

Start with the requested deliverable. A named style or approved reference goes straight to one proof. For an open brief, show three distinct compositions and let the user pick. Export or integrate immediately when the user has delegated that decision.

## Establish the composition

Open the hero or brief for the audience, copy footprint and palette. Then inspect the project detail that could give the artwork its subject: a distinctive interaction, an object users make, or a recognizable physical process. Use `scripts/scan_project.py <project>` to locate candidate files and artwork when needed. Read the relevant feature or inspect the asset itself. Treat filenames and industry labels as leads.

Before choosing a medium, describe one visible relationship in a sentence: **“Because the product does X, the viewer sees Y.”** For a speaking coach that reviews one recording as audio, video and transcript, that could be one pause repeated across three translucent impressions. A microphone silhouette only names the category. With a thin brief, derive the gesture from the stated outcome and flag the assumption. An explicitly requested style still leads.

For an exploratory sheet, make each direction answer a different question about this product: what the user manipulates, what changes through use, or what the result feels like. Name directions for the idea. Compare them with the headline covered. If swapping in a competitor's name would explain the picture just as well, rework the subject before polishing.

Choose the engine *after* the idea. For procedural work, translate the relationship into geometry (for instance explicit ribbon control points, focal placement or repeated intervals). Use an existing project-owned illustration or commission a scene through the image helper when the idea depends on a recognizable object, material or gesture. A preset can supply the finish. Consult [styles.md](references/styles.md) for parameters and optional surface references. Place the strongest silhouette clear of the actual copy footprint in both crops.

## Proof before export

Use the interpreter named in `PYTHON_PATH.txt`, or the repository's working virtual environment. If neither is available, create a local venv and install `requirements.txt`. Commands below use `$PY` for that interpreter and `$S` for the absolute skill directory. Keep recipes, raw art and proofs in the project's ignored `.legendary-backgrounds/` folder. Run the preview commands from that folder.

- **Abstract art** — use the seeded code renderer. Set the palette, `page_bg`, and normalized `text_zone` rectangle to match the brief. Keep one dominant form and a deliberate surface treatment. Judge grain or dither at display size.
- **Painted, pixel or photographic scenes** — use [prompting.md](references/prompting.md) and `scripts/codex_image.py --prompt-file options/a.txt --aspect landscape --out options/a-raw.png`. Add `--ref <image>` only when its technique helps the concept. Use an image-family recipe with `source: a-raw.png` next to that file. Reserve portrait generation for the selected scene. If generation fails, surface the helper's reason and use a procedural alternative when the brief permits it.

For exploration, vary silhouette, lighting and placement across options. Keep the real copy and canvas size consistent. Keep lettering, logos and UI out of the art.

```bash
"$PY" "$S/scripts/render.py" options/a.json --preview options/a.jpg --size 960x600
# Repeat for the other requested directions, then compare with the real copy.
"$PY" "$S/scripts/contact_sheet.py" options/sheet.jpg options/a.jpg options/b.jpg options/c.jpg \
  --labels "A · Horizon" "B · Particle field" "C · Dusk mesh" \
  --headline "<headline>" --sub "<subhead>" --align left
```

Use the site's alignment. Inspect the proof with copy at normal size. If the eye lands on a hotspot before the headline, move or dim the form. If the image feels empty, strengthen its silhouette before adding effects. Show the sheet and explain the design tradeoff in one line per option.

## Finish the selected direction

Preview portrait with `--size 1280x844 --portrait`. Use `mobile.params` to reposition procedural forms or `mobile_source` for separate portrait art. Set `mobile_text_zone` for the actual mobile copy. Inspect both proofs for clipped subjects, banding and noise over text.

```bash
"$PY" "$S/scripts/render.py" options/a.json --export "$PUBLIC/backgrounds" --masters masters
```

Keep masters private. The export produces desktop and mobile AVIF/WebP sets, a JPEG poster, a recipe, and a manifest. Check both `analysis.desktop` and `analysis.mobile` for text colour and minimum contrast in the specified zones. If either needs a scrim, adjust placement first, then use a feathered local scrim if needed. Recheck the final art against the real foreground colour.

For site integration, run the following with the site's actual paths and framework (react, astro or html).

```bash
"$PY" "$S/scripts/wire.py" masters/<name>.manifest.json --framework react \
  --public-url /backgrounds --component-dir "$PROJECT/src/components" --live-dir "$PROJECT/src/lib"
```

Mount the generated background as the first child of the existing positioned, isolated hero. Preserve its copy and layout. Match the bottom seam to the next section. For other frameworks, adapt the HTML snippet. The live layer supports reduced motion and offscreen pausing. Verify the real hero at desktop and phone widths, including image selection, text contrast and the transition to live motion. Deliver the requested image or integration with its recipe path and final asset sizes.
