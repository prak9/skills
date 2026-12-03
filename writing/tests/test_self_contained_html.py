from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/self_contained_html.py"
SAMPLE_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc\x00\x01"
    b"\x00\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82"
)
SYSTEM_CJK_TTC = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc")
SYSTEM_TTF = Path("/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf")


class SelfContainedHtmlTests(unittest.TestCase):
    def run_cli(self, *args: str, input_text: str | None = None) -> tuple[int, dict]:
        res = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args],
            input=input_text,
            text=True,
            capture_output=True,
        )
        data = json.loads(res.stdout) if res.stdout.strip() else {}
        return res.returncode, data

    def test_bundle_inlines_css_js_images_svg_and_passes_verify(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "css").mkdir()
            (root / "js").mkdir()
            (root / "assets").mkdir()

            (root / "assets/pixel.png").write_bytes(SAMPLE_PNG)
            (root / "assets/badge.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
                '<circle cx="5" cy="5" r="4" fill="teal"/></svg>',
                encoding="utf-8",
            )
            (root / "css/reset.css").write_text(
                "body { margin: 0; background-image: url('../assets/badge.svg'); }",
                encoding="utf-8",
            )
            (root / "css/main.css").write_text(
                "@import 'reset.css';\n.hero { color: #111; }",
                encoding="utf-8",
            )
            (root / "js/app.js").write_text(
                "window.__READY__ = true;",
                encoding="utf-8",
            )
            # Script containing literal </script> inside a JS string
            (root / "js/tricky.js").write_text(
                'window.__TPL__ = "<script>1</script>";',
                encoding="utf-8",
            )

            raw_html = root / "index.html"
            raw_html.write_text(
                """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <link rel="canonical" href="https://example.com/docs/report">
  <link rel="stylesheet" href="css/main.css">
</head>
<body>
  <h1>自包含单文件 HTML 测试</h1>
  <p>外部普通超链接应放行：<a href="https://example.com/ref">参考来源</a></p>
  <img src="assets/pixel.png" srcset="assets/pixel.png 1x, assets/badge.svg 2x" alt="示意图">
  <svg width="40" height="40" viewBox="0 0 40 40">
    <defs><linearGradient id="grad"><stop offset="0%" stop-color="#0af"/></linearGradient></defs>
    <rect width="40" height="40" fill="url(#grad)"/>
    <image href="assets/pixel.png" width="10" height="10"/>
  </svg>
  <script src="js/app.js"></script>
  <script src="js/tricky.js"></script>
</body>
</html>""",
                encoding="utf-8",
            )

            out_html = root / "dist/report.html"
            cli_args = ["bundle", str(raw_html), "-o", str(out_html)]
            font_source = SYSTEM_CJK_TTC if SYSTEM_CJK_TTC.is_file() else (SYSTEM_TTF if SYSTEM_TTF.is_file() else None)
            if font_source is not None:
                cli_args.extend(["--font", f"DocSans={font_source}:400:normal"])

            code, report = self.run_cli(*cli_args)
            self.assertEqual(0, code, report)
            self.assertEqual("ok", report["status"])
            self.assertEqual("pass", report["verification"]["status"])
            self.assertEqual(0, report["verification"]["leak_count"])
            self.assertGreaterEqual(report["bundle"]["inlined_stylesheets"], 2)
            self.assertEqual(2, report["bundle"]["inlined_scripts"])
            self.assertGreaterEqual(report["bundle"]["inlined_images"], 4)

            rendered = out_html.read_text(encoding="utf-8")
            self.assertIn("window.__READY__ = true;", rendered)
            self.assertIn("data:text/javascript;base64,", rendered)
            self.assertIn("url(#grad)", rendered)

            if font_source is not None:
                font_info = report["bundle"]["fonts"][0]
                self.assertTrue(font_info["subsetted"])
                # Subsetted CJK font for a short page should be well under 50 KB (vs >3 MB raw)
                self.assertLess(font_info["embedded_bytes"], 50_000)
                self.assertGreater(font_info["raw_bytes"], 1_000_000)

                v_code, v_report = self.run_cli("verify", str(out_html), "--require-embedded-fonts")
                self.assertEqual(0, v_code, v_report)
                self.assertEqual(1, v_report["embedded_font_faces"])

    def test_verify_detects_remote_cdn_google_fonts_and_relative_leaks(self) -> None:
        leaky_html = """<!DOCTYPE html>
<html>
<head>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter');
    @font-face { font-family: 'LocalLeak'; src: url('fonts/leak.woff2'); }
  </style>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body>
  <img src="./charts/fig1.png">
  <a href="https://github.com/example/repo">Normal hyperlink is allowed</a>
</body>
</html>"""
        code, report = self.run_cli("verify", "-", "--require-embedded-fonts", input_text=leaky_html)
        self.assertEqual(1, code)
        self.assertEqual("fail", report["status"])
        kinds = {item["kind"] for item in report["leaks"]}
        self.assertIn("css_import", kinds)
        self.assertIn("css_local_url", kinds)
        self.assertIn("remote_asset", kinds)
        self.assertIn("local_asset", kinds)
        self.assertIn("missing_embedded_fonts", kinds)
        # Normal <a href="https://github.com/..."> must never be reported as a leak
        leaked_refs = " ".join(item["ref"] for item in report["leaks"])
        self.assertNotIn("github.com", leaked_refs)


if __name__ == "__main__":
    unittest.main()
