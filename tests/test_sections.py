"""Static checks for the sections (stdlib unittest, also runs under pytest).

* every text-like setting printed into HTML must be escaped (no XSS through theme settings)
* schema JSON is valid and has presets
* inline JavaScript has valid syntax (node --check, skipped without Node.js)
* no external scripts, no innerHTML with settings
"""
import glob
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sorted(glob.glob(os.path.join(REPO, "sections", "*.liquid")))
SAFE_TYPES = {"color", "range", "number", "checkbox", "url", "image_picker", "select", "richtext", "color_background"}


def schema(text):
    m = re.search(r"\{%\s*schema\s*%\}(.*?)\{%\s*endschema\s*%\}", text, re.S)
    return json.loads(m.group(1))


class SectionTest(unittest.TestCase):
    def test_files_exist(self):
        self.assertEqual(len(FILES), 3)

    def test_schema_valid(self):
        for f in FILES:
            s = schema(open(f, encoding="utf-8").read())
            self.assertTrue(s.get("presets"), f)

    def test_text_settings_escaped(self):
        for f in FILES:
            text = open(f, encoding="utf-8").read()
            s = schema(text)
            types = {x["id"]: x["type"] for x in s.get("settings", [])}
            for b in s.get("blocks", []):
                types.update({x["id"]: x["type"] for x in b.get("settings", [])})
            body = text.split("{% schema %}")[0]
            for m in re.finditer(r"\{\{\s*(?:section|block)\.settings\.(\w+)\s*(\|[^}]*)?\}\}", body):
                sid, filters = m.group(1), m.group(2) or ""
                if types.get(sid) in SAFE_TYPES:
                    continue
                self.assertIn("escape", filters, f"{os.path.basename(f)}: {m.group(0)} is not escaped")

    def test_no_external_scripts_or_innerhtml(self):
        for f in FILES:
            text = open(f, encoding="utf-8").read()
            self.assertNotRegex(text, r"<script[^>]+src=", f)
            self.assertNotIn("innerHTML", text, f)
            self.assertNotRegex(text, r"\beval\(|new Function\(", f)

    @unittest.skipUnless(shutil.which("node"), "Node.js not installed")
    def test_js_syntax(self):
        for f in FILES:
            for i, js in enumerate(re.findall(r"<script>(.*?)</script>", open(f, encoding="utf-8").read(), re.S)):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tf:
                    tf.write(js)
                try:
                    r = subprocess.run(["node", "--check", tf.name], capture_output=True, text=True)
                    self.assertEqual(r.returncode, 0, f"{f} script {i}: {r.stderr}")
                finally:
                    os.unlink(tf.name)


if __name__ == "__main__":
    unittest.main()
