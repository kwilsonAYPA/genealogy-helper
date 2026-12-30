#!/usr/bin/env python3
"""Unit tests for research_log.py, name_variants.py, and build_page.py (stdlib only)."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
TOOLS = KIT / "tools"
SAMPLE = KIT / "example" / "sample_family.json"

sys.path.insert(0, str(TOOLS))
import build_page  # noqa: E402
import name_variants  # noqa: E402


class TestNameVariants(unittest.TestCase):
    def test_german_umlaut_expansion(self):
        v = name_variants.generate_variants("Schäfer", two_edits=True)
        self.assertIn("schaefer", v)
        self.assertTrue(any("sh" in x for x in v))

    def test_scottish_prefix(self):
        v = name_variants.generate_variants("MacPherson")
        self.assertTrue(any(x.startswith("mc") for x in v))

    def test_scandinavian_patronymic(self):
        v = name_variants.generate_variants("Andersson")
        self.assertIn("anderssen", v)
        self.assertIn("anderson", v)

    def test_wildcards_and_regex(self):
        w = name_variants.wildcard_queries("Lindholm")
        self.assertTrue(len(w) >= 2)
        rx = name_variants.variant_regex("Lindholm")
        self.assertTrue(len(rx) > 5)


class TestResearchLog(unittest.TestCase):
    def test_zero_without_control_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            res = subprocess.run(
                [
                    sys.executable, str(TOOLS / "research_log.py"), "--dir", td,
                    "search", "Worcester County, MA", "1850 Census", "1850",
                    "--read", "Sutton", "--who", "John Alderbrook", "--found", "none",
                ],
                capture_output=True, text=True,
            )
            self.assertNotEqual(res.returncode, 0)
            self.assertIn("--control", res.stderr)

    def test_zero_with_control_and_check(self):
        with tempfile.TemporaryDirectory() as td:
            res = subprocess.run(
                [
                    sys.executable, str(TOOLS / "research_log.py"), "--dir", td,
                    "search", "Worcester County, MA", "1850 Census", "1850",
                    "--read", "Sutton", "--who", "John Alderbrook", "--found", "none",
                    "--control", "Samuel Putnam appeared on p. 141",
                ],
                capture_output=True, text=True, check=True,
            )
            self.assertIn("logged", res.stdout)
            chk = subprocess.run(
                [sys.executable, str(TOOLS / "research_log.py"), "--dir", td, "check", "Worcester", "1850"],
                capture_output=True, text=True, check=True,
            )
            self.assertIn("1 searches", chk.stdout)
            self.assertIn("Samuel Putnam", chk.stdout)


class TestBuildPage(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(SAMPLE.read_text(encoding="utf-8"))

    def test_sample_validates_cleanly(self):
        errors, warnings = build_page.validate_tree(self.sample)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_living_stripped_and_share_anonymized(self):
        priv = build_page.protect_living(self.sample, share=False)
        clara = next(p for p in priv["people"] if p["id"] == "clara_living")
        self.assertNotIn("birth", clara)
        self.assertTrue(clara["living"])

        shared = build_page.protect_living(self.sample, share=True)
        raw = json.dumps(shared, ensure_ascii=False)
        self.assertNotIn("Clara Alderbrook", raw)
        self.assertNotIn("living-note", raw)

    def test_html_build_and_script_escape(self):
        d = copy.deepcopy(self.sample)
        d["people"][1]["summary"] = "test </script><script>alert(1)</script>"
        html_out = build_page.render_html(build_page.protect_living(d, share=False))
        self.assertIn("Alderbrook", html_out)
        self.assertNotIn("</script><script>alert(1)", html_out)
        self.assertNotIn("googleapis.com", html_out)
        self.assertNotIn("microsoft.com", html_out)


    def test_proven_with_index_only_warns(self):
        d = copy.deepcopy(self.sample)
        d["documents"][0]["image_read"] = False
        _, warnings = build_page.validate_tree(d)
        self.assertTrue(any("index-only" in w for w in warnings))

    def test_ancestor_above_lead_warns(self):
        d = copy.deepcopy(self.sample)
        arthur = next(p for p in d["people"] if p["id"] == "arthur_alderbrook")
        arthur["father_link"]["grade"] = "lead"
        _, warnings = build_page.validate_tree(d)
        self.assertTrue(any("above a 'lead'" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
