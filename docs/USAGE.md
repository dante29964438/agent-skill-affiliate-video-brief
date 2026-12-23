# How to use the Affiliate Video Brief skill

This guide explains, step by step, how to use this repository in three ways:

1. As an **agent skill** that an AI agent loads and follows
2. As a **command-line brief generator** that scaffolds a video plan for you
3. As a **production checklist** for a human presenter or editor

You do not need all three. Most people start with option 1 or 2, then use the
checklist in option 3 before publishing the finished video.

---

## What this skill produces

Given a product, an audience, and one main benefit, the skill produces a
scene-by-scene brief for a short vertical affiliate video. A complete brief
contains:

- A **continuity block**: the exact presenter, product, setting, and lighting
  description reused in every scene so nothing morphs between clips
- A **scene plan**: hook, demonstration, proof, objection handling, and call
  to action, each with a time range
- **Spoken lines** written to be said live to camera, in your chosen language
- **Camera direction** and an exact opening and ending frame for every scene,
  so each scene can continue from the previous scene's last frame
- A **quality checklist** for reviewing the finished video

The skill is generator-agnostic. The brief works with an AI video generator, a
human presenter filming on a phone, or a conventional editing workflow.

---

## Option 1: Use it as an agent skill

### Step 1 — Get the skill

Clone the repository:

```bash
git clone https://github.com/dante29964438/agent-skill-affiliate-video-brief.git
cd agent-skill-affiliate-video-brief
```

Or download just `SKILL.md` if your agent only needs the instructions.

### Step 2 — Install it where your agent looks for skills

Copy `SKILL.md` into your agent's skills directory. The exact location depends
on your agent framework; common patterns are a `skills/` folder in your
project or a personal skills directory in your home folder. Keep the file name
`SKILL.md` and keep its YAML frontmatter intact:

```yaml
---
name: affiliate-video-brief
description: Create a continuity-aware brief for a short-form affiliate product video...
---
```

The `name` identifies the skill. The `description` tells the agent **when** to
use it, so do not delete or shorten it.

If your agent does not support skill files, paste the contents of `SKILL.md`
into the conversation, or point the agent at this repository and tell it to
follow `SKILL.md`.

### Step 3 — Ask for a brief

Give the agent the product essentials. A good request looks like this:

```text
Use the affiliate-video-brief skill.

Product: ENJEBE Series women's raincoat set, dusty pink
Audience: women who commute by motorbike in the rainy season
Main benefit: stays dry in heavy rain and folds into its own pouch
Presenter: 20-year-old Indonesian woman, long dark hair, no hijab
Language: Indonesian, live dialogue to camera
Duration: 40 seconds, 5 scenes, vertical 9:16, 720p
Clean video: no captions, subtitles, or on-screen text
Call to action: tap the product link
```

The agent should respond with the continuity block, five scenes with spoken
lines and camera direction, a self-contained generator prompt per scene, and
the quality checklist.

### Step 4 — Generate or film scene by scene

1. Generate **Scene 1** first, using the model or presenter reference image
   plus the product reference photos.
2. Check the presenter's face, the product details, and the lip-sync before
   continuing. Fixing Scene 1 is cheap; fixing Scene 5 is not.
3. Start **Scene 2 from the last frame of Scene 1**, Scene 3 from the last
   frame of Scene 2, and so on. This is what makes the video feel continuous
   instead of like five separate clips.
4. Keep the continuity block identical in every prompt. Change only the
   scene's action, camera, and spoken line.
5. Stitch the scenes in order and confirm the total duration matches the
   brief.

### Step 5 — Review before publishing

Run through the quality checklist at the end of the brief. In particular:

- Same presenter and outfit in every scene
- Product color, shape, and logo never morph
- Dialogue is audible and background music never covers the voice
- No unwanted captions, subtitles, watermarks, or invented text
- Every claim in the script is true for the actual product

---

## Option 2: Use the brief generator script

The repository includes a dependency-free Python script that scaffolds a brief
in Markdown. You need Python 3.9 or newer; there is nothing to install.

### Quick start with the example

```bash
python3 scripts/make_brief.py \
  --input examples/example-input.json \
  --output brief.md
```

Open `brief.md` to see the generated scene plan. A pre-generated version is in
[`examples/example-brief.md`](../examples/example-brief.md).

### Generate your own brief from flags

```bash
python3 scripts/make_brief.py \
  --product "foldable travel backpack" \
  --audience "daily commuters" \
  --benefit "packs flat, then expands for a laptop and gym kit" \
  --language Indonesian \
  --duration 40 \
  --scenes 5
```

Without `--output`, the brief prints to your terminal.

### Use a JSON input file

For repeatable briefs, save your product details as JSON and reuse the file:

```json
{
  "product": "foldable travel backpack",
  "audience": "kamu yang tiap hari commuting",
  "benefit": "tas ini bisa dilipat rata, lalu dibuka lagi untuk laptop dan perlengkapan gym",
  "language": "Indonesian",
  "duration": 40,
  "scenes": 5,
  "presenter": "a 20-year-old presenter with natural long dark hair, wearing a plain cream top",
  "call_to_action": "Klik tautan produknya untuk lihat detail dan pilihan warnanya."
}
```

Then run:

```bash
python3 scripts/make_brief.py --input my-product.json --output brief.md
```

### Input fields

| Field | Required | Meaning |
| --- | --- | --- |
| `product` | Yes | Product name and variant, exactly as it should appear on screen |
| `audience` | Yes | Who the video is for, in words you could say out loud |
| `benefit` | Yes | The single strongest benefit, phrased as a spoken line |
| `language` | No | Language of the spoken lines (default: English; Indonesian templates included) |
| `duration` | No | Total video length in seconds (default: 40) |
| `scenes` | No | Number of scenes (default: 5; cannot exceed the duration) |
| `presenter` | No | Presenter description reused in the continuity block |
| `call_to_action` | No | Final spoken line telling viewers what to do next |

### What the script does and does not do

The script splits your duration into scenes, assigns each scene a narrative
role (hook, demonstration, proof, objection handling, call to action), and
writes template spoken lines around your benefit. It is a **scaffold**: replace
the template lines with product-specific demonstration and proof before you
generate or film. It will not invent prices, specifications, or claims for
you, and neither should you.

### Run the tests

```bash
python3 -m unittest discover -s tests -v
```

---

## Option 3: Use it as a production checklist

Even without an agent or the script, `SKILL.md` works as a manual workflow:

1. **Lock continuity first.** Write down the presenter, outfit, product
   variant, setting, and lighting before planning any scene.
2. **Structure the arc.** Hook, demonstration, proof, objection, call to
   action. Show the product being used, not merely held.
3. **Keep lines short.** Roughly 18–22 spoken words per 8 seconds is a
   practical ceiling; fewer is better.
4. **Plan ending frames.** Decide exactly how each scene ends so the next one
   can begin there.
5. **Check the final video** against the quality checklist before posting.

---

## Troubleshooting

**The presenter changes between scenes.**
Reuse the identical continuity block and start each scene from the previous
scene's last frame. If your generator supports a character reference image,
use the same one for every scene.

**The product logo or color morphs.**
Add product reference photos, name the exact variant and logo placement in the
continuity block, and avoid close-ups that force the model to redraw small
text.

**There is dialogue but no music, or the music covers the voice.**
Many generators treat background music as optional and prioritize speech. Ask
for music explicitly in the prompt, keep it low in the mix, or add a music
track during editing with the dialogue ducked above it.

**Captions or random text appear on screen.**
State "no captions, no subtitles, no watermark, no on-screen text" in the
continuity block of every scene, not just the first.

**The video is shorter than planned.**
Generators often trim scene lengths. Check each clip's real duration, and if
the total falls short, lengthen the demonstration scene rather than speeding
up the dialogue.

---

## Limitations

- The brief cannot verify product claims. Only advertise what the product
  actually does, and confirm prices and discounts at publishing time.
- Template spoken lines are starting points. Rewrite them in your own voice
  and your audience's language before recording.
- Video generators vary. If a generator cannot continue from a last frame,
  generate the whole video in one pass or cut on action to hide the joins.
