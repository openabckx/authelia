"""Offline generation contracts. Runtime rendering is tested in customization_test.go."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class EmailMoldeTests(unittest.TestCase):
    def test_generation_and_invalid_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            brand = json.loads((ROOT / "email-molde/brand.example.json").read_text())
            for key, value in [(None, None), ("primary_color", "red; color:white"),
                               ("logo_url", "javascript:alert(1)"),
                               ("footer_url", "https://user:pass@example.com"),
                               ("product_name", '{{ env "HOME" }}'),
                               ("product_name", "line\nbreak")]:
                candidate = brand | ({key: value} if key else {})
                config = tmp / "brand.json"
                config.write_text(json.dumps(candidate))
                output = tmp / (key or "valid")
                command = [sys.executable, str(ROOT / "email-molde/render.py"),
                           "--brand", str(config), "--output", str(output)]
                result = subprocess.run(command, capture_output=True, text=True)
                if key:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertFalse(output.exists())
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(len(list(output.iterdir())), 6)
                    for file in output.iterdir():
                        data = file.read_bytes()
                        self.assertIn(b"\r\n", data)
                        self.assertNotIn(b"\n", data.replace(b"\r\n", b""))
                        self.assertNotIn(b"@@", data)
                    repeat = subprocess.run(command, capture_output=True)
                    self.assertNotEqual(repeat.returncode, 0, "must not overwrite an operator directory")

    def test_html_token_escaping_and_empty_logo(self):
        spec = importlib.util.spec_from_file_location("molde", ROOT / "email-molde/render.py")
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        brand = json.loads((ROOT / "email-molde/brand.example.json").read_text())
        brand.update(product_name='A & <B> "Company"', logo_url="")
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "rendered"
            module.render(brand, output)
            html = (output / "Event.html").read_text()
            self.assertIn("A &amp; &lt;B&gt; &quot;Company&quot;", html)
            self.assertNotIn("<img", html)
            self.assertIn('A & <B> "Company"', (output / "Event.txt").read_text())


if __name__ == "__main__":
    unittest.main()
