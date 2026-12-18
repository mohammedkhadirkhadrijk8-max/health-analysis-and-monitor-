import contextlib
import io
import os
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

SCRIPT = Path(__file__).with_name("index.python").resolve()


class ReaderTests(unittest.TestCase):
    def setUp(self):
        temp = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(contextlib.chdir(temp))
        self.enterContext(patch.dict(os.environ, {"GEMINI_API_KEY": "offline-placeholder"}, clear=True))
        self.client = self.enterContext(patch("google.genai.Client"))
        self.models = self.client.return_value.__enter__.return_value.models
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.output = Path("blood_report_analysis.txt")
        Image.new("RGB", (128, 64), "white").save("sample.png")

    def run_reader(self):
        runpy.run_path(str(SCRIPT), run_name="__main__")

    def test_missing_key(self):
        del os.environ["GEMINI_API_KEY"]
        with self.assertRaisesRegex(SystemExit, "GEMINI_API_KEY"):
            self.run_reader()
        self.client.assert_not_called()

    def test_invalid_image(self):
        os.environ["REPORT_IMAGE"] = "absent.png"
        with self.assertRaisesRegex(SystemExit, "REPORT_IMAGE"):
            self.run_reader()
        self.client.assert_not_called()

    def test_configured_model(self):
        os.environ["GEMINI_MODEL"] = "example"
        self.models.generate_content.return_value.text = "Synthetic example"
        self.run_reader()
        self.models.list.assert_not_called()
        self.assertEqual(self.output.read_text(), "Synthetic example")

    def test_no_text_preserves_file(self):
        os.environ["GEMINI_MODEL"] = "example"
        self.output.write_text("Previous result")
        self.models.generate_content.return_value.text = None
        with self.assertRaisesRegex(SystemExit, "no text"):
            self.run_reader()
        self.assertEqual(self.output.read_text(), "Previous result")

    def test_safe_api_error(self):
        self.models.list.side_effect = ValueError("offline-placeholder")
        with self.assertRaises(SystemExit) as error:
            self.run_reader()
        self.assertNotIn("offline-placeholder", str(error.exception))
        self.assertFalse(self.output.exists())
