import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from make_brief import build_brief, split_duration  # noqa: E402


class SplitDurationTests(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(
            split_duration(40, 5),
            [(0, 8), (8, 16), (16, 24), (24, 32), (32, 40)],
        )

    def test_uneven_split_sums_to_duration(self):
        ranges = split_duration(41, 5)
        self.assertEqual(ranges[0][0], 0)
        self.assertEqual(ranges[-1][1], 41)
        self.assertEqual(sum(end - start for start, end in ranges), 41)

    def test_rejects_more_scenes_than_seconds(self):
        with self.assertRaises(ValueError):
            split_duration(4, 5)


class BuildBriefTests(unittest.TestCase):
    def test_brief_contains_continuity_and_all_scenes(self):
        brief = build_brief(
            product="foldable travel backpack",
            audience="daily commuters",
            benefit="it packs flat and expands when needed",
            duration=40,
            scenes=5,
        )
        self.assertIn("Continuity block", brief)
        self.assertIn("Scene 1 (0–8s) — Hook", brief)
        self.assertIn("Scene 5 (32–40s) — Call to action", brief)
        self.assertIn("Quality checklist", brief)

    def test_brief_requires_essentials(self):
        with self.assertRaises(ValueError):
            build_brief(product="", audience="commuters", benefit="packs flat")


if __name__ == "__main__":
    unittest.main()
