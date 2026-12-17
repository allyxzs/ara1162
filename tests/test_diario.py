import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from diario_gestantes.core import analyze, chart_svg, demo  # noqa: E402
from diario_gestantes.server import route  # noqa: E402
from diario_gestantes.web import PAGE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_summary(self):
        d = demo()
        self.assertEqual(d["count"], 6)
        self.assertEqual(d["avg_intensity"], 4.2)
        self.assertEqual(d["peak_week"], 22)
        self.assertEqual(d["flags"], [])

    def test_flags_high_rising_sleep(self):
        d = analyze([
            {"week": 30, "intensity": 2, "mood": 6, "sleep_hours": 5},
            {"week": 31, "intensity": 9, "mood": 4, "sleep_hours": 5},
        ])
        self.assertIn("high", d["flags"])
        self.assertIn("rising", d["flags"])
        self.assertIn("sleep", d["flags"])

    def test_validation(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([{"week": 50, "intensity": 3, "mood": 5, "sleep_hours": 7}])
        with self.assertRaises(ValueError):
            analyze([{"week": 20, "intensity": 11, "mood": 5, "sleep_hours": 7}])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())


class ApiTest(unittest.TestCase):
    def test_health_demo_analyze(self):
        status, _, body = route("GET", "/api/health")
        self.assertEqual(status, 200)
        data = json.loads(body)
        self.assertEqual(data["agente"], "ara1162")
        self.assertEqual(data["porta"], 11620)
        status, _, body = route("POST", "/api/analyze", json.dumps(
            {"entries": [{"week": 20, "intensity": 3, "mood": 7, "sleep_hours": 7}]}).encode())
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["count"], 1)
        status, _, _ = route("POST", "/api/analyze", b"{}")
        self.assertEqual(status, 400)


class I18nTest(unittest.TestCase):
    def keys(self, segment):
        return re.findall(r'(?:^|[{,]\s*)"([a-z_]+)":', segment)

    def test_trilingual_page(self):
        self.assertIn("localStorage", PAGE)
        self.assertIn("ara1162-lang", PAGE)
        en = PAGE.split('"en": {')[1].split('}, "pt"')[0]
        pt = PAGE.split('"pt": {')[1].split('}, "es"')[0]
        es = PAGE.split('"es": {')[1].split("}};")[0]
        self.assertGreaterEqual(len(self.keys(en)), 18)
        self.assertEqual(self.keys(en), self.keys(pt))
        self.assertEqual(self.keys(en), self.keys(es))

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                txt = fh.read()
            self.assertIn("README.pt-BR.md", txt)
            self.assertIn("README.es.md", txt)
            self.assertIn("demo.gif", txt)


if __name__ == "__main__":
    unittest.main()
