#!/usr/bin/env python3
"""Generate a continuity-aware affiliate video brief as Markdown.

Dependency-free: Python 3.9+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCENE_ROLES = [
    ("Hook", "Name the problem or show the surprising result immediately."),
    ("Demonstration", "Show the product being used, not merely held."),
    ("Proof", "Show one visible detail that supports the main benefit."),
    ("Objection handling", "Answer the most likely doubt in one line."),
    ("Call to action", "Give one clear next step, spoken to camera."),
]


def split_duration(duration: int, scenes: int) -> list[tuple[int, int]]:
    """Split ``duration`` seconds into ``scenes`` contiguous ranges.

    Ranges differ by at most one second and always sum to ``duration``.
    """
    if duration <= 0:
        raise ValueError("duration must be positive")
    if scenes <= 0:
        raise ValueError("scenes must be positive")
    if scenes > duration:
        raise ValueError("scenes cannot exceed duration in seconds")

    base, remainder = divmod(duration, scenes)
    ranges: list[tuple[int, int]] = []
    start = 0
    for index in range(scenes):
        length = base + (1 if index < remainder else 0)
        ranges.append((start, start + length))
        start += length
    return ranges


def scene_role(index: int, scenes: int) -> tuple[str, str]:
    """Return the narrative role for a scene, for any scene count."""
    if scenes == 1:
        return ("Hook to call to action", "Problem, demonstration, proof, and next step in one take.")
    if index == 0:
        return SCENE_ROLES[0]
    if index == scenes - 1:
        return SCENE_ROLES[-1]
    middle = SCENE_ROLES[1:-1]
    return middle[min(index - 1, len(middle) - 1)] if index - 1 < len(middle) else (
        "Demonstration",
        "Show another real use of the product.",
    )


def build_brief(
    *,
    product: str,
    audience: str,
    benefit: str,
    language: str = "English",
    duration: int = 40,
    scenes: int = 5,
    presenter: str = "one consistent presenter in the same outfit throughout",
    call_to_action: str = "Tap the product link to see the details.",
) -> str:
    """Build a Markdown brief from the product essentials."""
    product = product.strip()
    audience = audience.strip()
    benefit = benefit.strip()
    if not product or not audience or not benefit:
        raise ValueError("product, audience, and benefit are all required")

    ranges = split_duration(duration, scenes)
    lines: list[str] = [
        f"# Affiliate video brief: {product}",
        "",
        f"- **Audience:** {audience}",
        f"- **Main benefit:** {benefit}",
        f"- **Language:** {language}",
        f"- **Duration:** {duration} seconds across {scenes} scene(s)",
        "- **Format:** vertical 9:16 unless otherwise requested",
        "",
        "## Continuity block (reuse verbatim in every scene)",
        "",
        "```text",
        f"Same presenter in every scene: {presenter}.",
        f"Same product in every scene: {product}, unchanged color, shape, and branding.",
        "Same setting and lighting throughout. Photorealistic, natural skin texture.",
        "No captions, no subtitles, no watermark, no extra logos, no morphing details.",
        "```",
        "",
        "## Scenes",
        "",
    ]

    for index, (start, end) in enumerate(ranges):
        role, purpose = scene_role(index, scenes)
        if index == 0:
            opening = "Presenter faces the camera holding the product at chest height."
        else:
            opening = "Continue exactly from the previous scene's ending frame."
        indonesian = language.strip().lower() in {"indonesian", "bahasa indonesia", "id"}
        if index == scenes - 1:
            spoken = call_to_action
            ending = "Presenter smiles at the camera, product clearly visible. Hold the final frame."
        elif index == 0:
            spoken = (
                f"Buat {audience}, lihat ini: {benefit}."
                if indonesian
                else f"If you are one of the {audience}, watch this: {benefit}."
            )
            ending = "Presenter lowers the product slightly and turns toward the demonstration area."
        else:
            templates_id = {
                "Demonstration": f"Lihat cara pakainya: {benefit}.",
                "Proof": f"Ini buktinya: {benefit}.",
                "Objection handling": f"Khawatir ribet? Justru {benefit}.",
            }
            templates_en = {
                "Demonstration": f"Watch how it works: {benefit}.",
                "Proof": f"Here is the proof: {benefit}.",
                "Objection handling": f"Worried it is a hassle? Actually, {benefit}.",
            }
            templates = templates_id if indonesian else templates_en
            spoken = templates.get(role, f"{benefit}.")
            ending = "Presenter returns to a neutral pose facing the camera, product in hand."

        lines.extend(
            [
                f"### Scene {index + 1} ({start}–{end}s) — {role}",
                "",
                f"- **Purpose:** {purpose}",
                f"- **Opening frame:** {opening}",
                "- **Camera:** medium shot, gentle push-in; presenter looks into the lens while speaking.",
                f"- **Spoken line ({language}, live to camera):** “{spoken}”",
                "- **Audio:** dialogue first; background music low enough to never mask speech.",
                f"- **Ending frame:** {ending}",
                "",
            ]
        )

    lines.extend(
        [
            "## Quality checklist",
            "",
            "- [ ] Same presenter, outfit, product variant, and setting in every scene",
            "- [ ] Each scene continues from the previous scene's ending frame",
            "- [ ] Dialogue is audible and lip-sync is plausible",
            "- [ ] No unwanted captions, subtitles, watermarks, or invented text",
            "- [ ] Every product claim is supported by the source material",
            "- [ ] The call to action matches where viewers can actually buy or learn more",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="JSON file with brief fields")
    parser.add_argument("--product")
    parser.add_argument("--audience")
    parser.add_argument("--benefit")
    parser.add_argument("--language", default="English")
    parser.add_argument("--duration", type=int, default=40)
    parser.add_argument("--scenes", type=int, default=5)
    parser.add_argument("--presenter", default="one consistent presenter in the same outfit throughout")
    parser.add_argument("--call-to-action", default="Tap the product link to see the details.")
    parser.add_argument("--output", type=Path, help="Write Markdown here instead of stdout")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    values: dict[str, object] = {}
    if args.input:
        values.update(json.loads(args.input.read_text(encoding="utf-8")))
    # Explicit flags win over the input file, except for parser defaults that
    # the caller did not set; the simple approach below keeps CLI use obvious.
    for key in ("product", "audience", "benefit"):
        value = getattr(args, key)
        if value:
            values[key] = value
    for key in ("language", "duration", "scenes", "presenter"):
        values.setdefault(key, getattr(args, key))
    values.setdefault("call_to_action", args.call_to_action)

    try:
        brief = build_brief(**values)  # type: ignore[arg-type]
    except (TypeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    if args.output:
        args.output.write_text(brief, encoding="utf-8")
    else:
        print(brief)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
