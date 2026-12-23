# Affiliate Video Brief — Agent Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-blueviolet)](SKILL.md)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](scripts/make_brief.py)
[![Tests](https://img.shields.io/badge/Tests-passing-brightgreen.svg)](tests/test_make_brief.py)
[![GitHub stars](https://img.shields.io/github/stars/dante29964438/agent-skill-affiliate-video-brief?style=social)](https://github.com/dante29964438/agent-skill-affiliate-video-brief/stargazers)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/dante29964438/agent-skill-affiliate-video-brief/pulls)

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

## How to use this skill

New here? Read the **[detailed usage guide](docs/USAGE.md)**. It walks through
installing the skill in an agent, asking for a brief with a copy-paste example
request, generating scenes one by one from the previous scene's last frame,
using the brief-generator script with every input field explained, and
troubleshooting presenter drift, morphing logos, missing music, and unwanted
captions.

## Repository layout

```text
.
├── SKILL.md                  # Instructions an agent loads to use the skill
├── docs/
│   └── USAGE.md              # Detailed step-by-step usage guide
├── scripts/
│   └── make_brief.py         # Dependency-free brief generator
├── examples/
│   ├── example-input.json    # Sample product input
│   └── example-brief.md      # Brief generated from the sample input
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
