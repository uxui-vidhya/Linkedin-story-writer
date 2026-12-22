import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills" / "check-post" / "scripts" / "check_draft.py"
spec = importlib.util.spec_from_file_location("check_draft", SCRIPT)
check_draft = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_draft)

BAD = (
    "In today's fast-paced world, I'm thrilled to announce my journey \u2014 a game-changer \u2014 truly.\n\n"
    "It's not just a tool, it's a mindset.\n\n"
    "The result? We leverage robust workflows\u200b to unlock growth.\n\n"
    "Want to know the secret? #a #b #c #d"
)

GOOD = (
    "Last Tuesday I watched a user spend four minutes looking for the save button.\n\n"
    "It was right there, top right, where we had always put it. She just never looked up.\n\n"
    "I'd run maybe twenty of these sessions, and I thought I knew where people looked. I didn't. "
    "Most of them scrolled straight to the bottom of the screen first, because that's where their banking app "
    "keeps its main action.\n\n"
    "So we moved save to a sticky bar at the bottom. In the next round, [number] of 6 people found it alone.\n\n"
    "Now I ask one extra question at the start of every test: which apps do you use most?"
)


class CheckDraftTests(unittest.TestCase):
    def test_bad_draft_is_flagged(self):
        r = check_draft.check(BAD)
        phrases = {p["phrase"] for p in r["stock_phrases"]}
        for p in ["fast-paced world", "thrilled to announce", "journey", "game-changer", "leverage", "robust", "unlock"]:
            self.assertIn(p, phrases)
        self.assertEqual(r["em_dashes"], 2)
        self.assertIn("zero-width space", r["invisible_characters"])
        self.assertEqual(r["hashtags"], 4)
        shapes = " ".join(r["sentence_shapes"])
        self.assertIn("empty contrast", shapes)
        self.assertIn("reveal bridge", shapes)
        self.assertIn("fake question", shapes)
        self.assertNotEqual(r["verdict"], "ready to review")

    def test_good_draft_passes_and_lists_placeholder(self):
        r = check_draft.check(GOOD)
        self.assertEqual(r["flags"], [])
        self.assertEqual(r["placeholders"], ["[number]"])

    def test_fix_removes_invisible_characters(self):
        fixed = check_draft.fix("a\u200bb\u00a0c \u201cq\u201d\u2026")
        self.assertEqual(fixed, 'ab c "q"...')

    def test_too_long(self):
        r = check_draft.check("word " * 700)
        self.assertTrue(any("Too long" in f for f in r["flags"]))

    def test_phrase_needs_word_boundary(self):
        r = check_draft.check("We unlocked nothing. The journeyman fixed the robustness of nothing.")
        phrases = {p["phrase"] for p in r["stock_phrases"]}
        self.assertIn("unlock", phrases)
        self.assertNotIn("journey", phrases)


if __name__ == "__main__":
    unittest.main()
