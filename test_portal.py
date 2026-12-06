import json, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SLUGS = ['invoice', 'csv-cleaner', 'json-csv-sql', 'profit-roas', 'image-compressor', 'markdown-pdf', 'dev-toolbox', 'word-counter', 'password-hash', 'diff-checker', 'color-contrast', 'utm-builder', 'freelance-rate', 'sql-xml-formatter', 'time-tracker']

class TestZanpathToolsPortal(unittest.TestCase):
    def test_homepage_and_seo_assets(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("https://zanpath.com/", home)
        self.assertIn("https://ko-fi.com/creekyank/shop", home)
        self.assertIn("application/ld+json", home)
        sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://tools.zanpath.com/", sm)
        for s in SLUGS:
            self.assertIn(f"https://tools.zanpath.com/{s}/", sm)

    def test_all_ten_tool_subpages_valid_schema_and_links(self):
        for s in SLUGS:
            p = ROOT / s / "index.html"
            self.assertTrue(p.exists(), f"Missing {p}")
            html = p.read_text(encoding="utf-8")
            self.assertIn(f'rel="canonical" href="https://tools.zanpath.com/{s}/"', html)
            self.assertIn("https://zanpath.com/", html)
            self.assertIn("https://ko-fi.com/", html)
            schemas = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            self.assertGreaterEqual(len(schemas), 2, f"Missing JSON-LD on {s}")
            for raw in schemas:
                json.loads(raw)

if __name__ == "__main__":
    unittest.main()
