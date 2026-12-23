---
name: affiliate-video-brief
description: Create a continuity-aware brief for a short-form affiliate product video, including scene prompts, live dialogue, camera direction, and a quality checklist. Use when asked to plan, prompt, or review a vertical product ad, unboxing, demonstration, or presenter-led affiliate video.
---

# Affiliate Video Brief

Create a brief that a video generator, presenter, or editor can execute without
having to guess what stays consistent between scenes.

## 1. Collect the essentials

Establish these before writing scenes. Ask only for details that would change
the result; otherwise make a sensible choice and state it.

- Product name and the exact variant, color, and visible branding
- Target audience and the one problem the product solves
- The single strongest benefit, plus one piece of visible proof
- Presenter: age range, appearance, wardrobe, and whether they speak on camera
- Language and tone of the spoken lines
- Duration, aspect ratio, and resolution
- Whether captions or other on-screen text are wanted
- The call to action, without inventing a price, discount, or product claim

Never invent product specifications, prices, certifications, or results. Mark
anything unverified as a placeholder for the product owner to confirm.

## 2. Lock continuity before writing scenes

Write a short continuity block and reuse it verbatim in every scene prompt:

```text
Same presenter in every scene: [appearance, hair, wardrobe].
Same product in every scene: [variant, color, logo placement, condition].
Same setting and lighting: [location, time of day, light direction].
Photorealistic, natural skin texture, no captions, no subtitles,
no watermark, no extra logos, no morphing product details.
```

When generating scene by scene, start each new scene from the last frame of
the previous scene. Describe the exact ending pose of one scene and use it as
the opening pose of the next.

## 3. Structure the video

Use this arc unless the user asks for another one:

1. **Hook** — name the problem or show the surprising result immediately.
2. **Demonstration** — show the product being used, not merely held.
3. **Proof** — one visible detail that supports the main benefit.
4. **Objection handling** — answer the most likely doubt in one line.
5. **Call to action** — one clear next step, spoken to camera.

For a 40-second video, five 8-second scenes work well. Keep each spoken line
short enough to say naturally inside its scene; roughly 18–22 words per
8 seconds is a practical ceiling, and fewer is better.

## 4. Write each scene

For every scene, provide:

- **Time range** and purpose
- **Opening frame** — where the presenter and product are at the start
- **Action** — one main action, described in order
- **Camera** — framing, movement, and whether the presenter looks at the lens
- **Spoken line** — in the requested language, written to be said aloud
- **Audio** — dialogue first; background music low enough to never mask speech
- **Ending frame** — the exact pose the next scene continues from
- **Generator prompt** — a self-contained prompt combining the continuity
  block with this scene's action, camera, dialogue, and audio

Prefer live-to-camera dialogue when the user wants the video to feel
interactive. Say explicitly that the presenter speaks the line on camera with
matching lip movement; do not leave the model to choose between voiceover and
dialogue.

## 5. Quality checklist

Before calling the video finished, verify:

- [ ] Total duration and aspect ratio match the brief
- [ ] The presenter is recognizably the same person in every scene
- [ ] Product color, shape, logo, and details do not morph
- [ ] Each scene continues from the previous scene's ending pose
- [ ] Dialogue is audible, in the right language, and lip-sync is plausible
- [ ] Background music or ambient sound does not cover the voice
- [ ] No unwanted captions, subtitles, watermarks, or invented text
- [ ] Every product claim in the script is supported by the source material
- [ ] The call to action matches where the viewer can actually buy or learn more

## Helper script

`scripts/make_brief.py` in this repository generates a first-draft Markdown
brief from a product, audience, benefit, language, duration, and scene count.
Use it as a scaffold, then replace the generic lines with product-specific
demonstration and proof.
