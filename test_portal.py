import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEB_SLUGS = [
    "invoice", "csv-cleaner", "json-csv-sql", "profit-roas", "image-compressor",
    "markdown-pdf", "dev-toolbox", "word-counter", "password-hash", "diff-checker",
    "color-contrast", "utm-builder", "freelance-rate", "sql-xml-formatter", "time-tracker",
    "doc-to-markdown", "pdf-suite", "image-watermark", "ocr-whisper",
    "qr-generator", "image-to-pdf", "base64-studio", "yaml-json",
    "timestamp-timezone", "css-studio", "pomodoro-kanban",
]
DESKTOP_SLUGS = [
    "ecommerce-product-video-clipper",
    "amazon-white-background-batcher",
    "pdf-batch-compressor-merger",
    "etsy-shopify-image-watermark-renamer",
    "invoice-receipt-ocr-to-excel",
    "excel-csv-dedupe-merger",
    "qr-barcode-bulk-label-studio",
    "markdown-docx-batch-converter",
    "duplicate-file-finder-cleaner",
    "bulk-file-renamer-organizer",
    "compress-image-to-specific-kb",
    "heic-to-jpg-batch-converter",
    "bank-statement-pdf-to-csv",
]


class TestZanpathToolsPortal(unittest.TestCase):
    def test_homepage_and_seo_assets(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("https://www.zanpath.com", home)
        self.assertIn("https://ko-fi.com/creekyank/shop", home)
        self.assertNotIn("cdn.paddle.com", home)
        self.assertNotIn("zpOpenPaddle", home)
        self.assertIn("application/ld+json", home)
        for ds in DESKTOP_SLUGS:
            self.assertIn(f"/desktop/{ds}/", home)
            self.assertIn(f"https://dl.zanpath.com/tools/{ds}/", home)
        sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://tools.zanpath.com/", sm)
        for s in WEB_SLUGS:
            self.assertIn(f"https://tools.zanpath.com/{s}/", sm)
        for ds in DESKTOP_SLUGS:
            self.assertIn(f"https://tools.zanpath.com/desktop/{ds}/", sm)

    def test_all_web_tool_subpages_valid_schema_and_links(self):
        for s in WEB_SLUGS:
            p = ROOT / s / "index.html"
            self.assertTrue(p.exists(), f"Missing {p}")
            html = p.read_text(encoding="utf-8")
            self.assertIn(f'rel="canonical" href="https://tools.zanpath.com/{s}/"', html)
            self.assertIn("https://www.zanpath.com", html)
            self.assertIn("https://ko-fi.com/", html)
            self.assertNotIn("zpOpenPaddle", html)
            schemas = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            self.assertGreaterEqual(len(schemas), 2, f"Missing JSON-LD on {s}")
            for raw in schemas:
                json.loads(raw)

    def test_all_desktop_tool_subpages_and_legal_pages(self):
        for ds in DESKTOP_SLUGS:
            p = ROOT / "desktop" / ds / "index.html"
            self.assertTrue(p.exists(), f"Missing {p}")
            html = p.read_text(encoding="utf-8")
            self.assertIn(f'rel="canonical" href="https://tools.zanpath.com/desktop/{ds}/"', html)
            self.assertIn(f"https://dl.zanpath.com/tools/{ds}/", html)
            self.assertIn("https://ko-fi.com/creekyank/shop", html)
            self.assertIn("ca-pub-6266608093166835", html)
            self.assertIn("zp-analytics-tracker", html)
        for legal in ("privacy", "terms", "refund", "about"):
            lp = ROOT / legal / "index.html"
            self.assertTrue(lp.exists(), f"Missing {lp}")
            lhtml = lp.read_text(encoding="utf-8")
            self.assertNotIn("Paddle.com", lhtml)
            self.assertIn("Ko-fi", lhtml)


if __name__ == "__main__":
    unittest.main()
