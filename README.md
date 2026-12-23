# Affiliate Video Brief — Agent Skill

An agent skill for turning a product into a continuity-aware, short-form
affiliate video brief: scene-by-scene prompts, spoken lines, camera direction,
and a final quality checklist.

It is designed for vertical product videos where the same presenter, outfit,
and product must stay consistent from the first frame to the last.

## What this skill helps an agent do

- Split a target duration into a hook, demonstration, proof, and call to action
- Keep one presenter and one product consistent across every scene
- Write live-to-camera dialogue instead of relying only on voiceover
- Plan each scene so it can continue from the previous scene's last frame
- Avoid accidental captions, watermarks, logos, and unreadable on-screen text
- Check the finished video for continuity, lip-sync, audio, and product accuracy

## Repository layout

```text
.
├── SKILL.md                  # Instructions an agent loads to use the skill
├── scripts/
│   └── make_brief.py         # Dependency-free brief generator
├── examples/
│   └── example-input.json    # Sample product input
├── tests/
│   └── test_make_brief.py    # Unit tests for the generator
└── LICENSE
```

## Quick start

Generate a brief from the included example:

```bash
python3 scripts/make_brief.py \
  --input examples/example-input.json \
  --output brief.md
```

Or pass the essentials directly:

```bash
python3 scripts/make_brief.py \
  --product "foldable travel backpack" \
  --audience "daily commuters" \
  --benefit "packs flat, then expands for a laptop and gym kit" \
  --language Indonesian \
  --duration 40 \
  --scenes 5
```

The generator prints Markdown to stdout unless `--output` is given.

## Run the tests

```bash
python3 -m unittest discover -s tests -v
```

## Using it as an agent skill

Copy `SKILL.md` into your agent's skills directory, or point your agent at this
repository and ask it to follow `SKILL.md`. The skill is intentionally
generator-agnostic: the resulting brief can be used with a video model, a human
presenter, or a conventional editing workflow.

## License

MIT. See [LICENSE](LICENSE).
