"""Keep configured section placement consistent across PDF, Word and text."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import resume_render as renderer
from pypdf import PdfReader


class SupportingSectionPlacementTest(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "tests/fixtures/resume.json").read_text())
        self.policy = json.loads((ROOT / "config/resume-policy.json").read_text())
        self.model["layout"]["activities_heading"] = "Mentoring"
        self.model["activities"] = [{
            "primary": {"text": "Community Lab", "source_ref": "fixture-activity"},
            "secondary": None, "date": None,
            "details": [{"text": "Mentored developers on data imports.", "source_ref": "fixture-activity"}],
        }]
        self.model["education"] = [{
            "primary": {"text": "Example Degree", "source_ref": "fixture-education"},
            "secondary": None, "date": None, "details": [],
        }]

    def test_placement_preserves_content_in_all_formats(self):
        with tempfile.TemporaryDirectory() as temporary:
            for position in (None, "default", "after-experience"):
                with self.subTest(position=position):
                    model = copy.deepcopy(self.model)
                    if position is not None:
                        model["layout"]["activities_position"] = position
                    renderer.validate_model(model, self.policy)
                    pdf = Path(temporary) / "resume.pdf"
                    docx = Path(temporary) / "resume.docx"
                    renderer.render_pdf(model, self.policy, pdf)
                    renderer.render_docx(model, self.policy, docx)
                    texts = {
                        "pdf": "\n".join(page.extract_text() for page in PdfReader(pdf).pages),
                        "docx": renderer.extract_docx(docx)[0],
                        "text": "\n".join(renderer.resume_lines(model)),
                    }
                    for format_name, text in texts.items():
                        with self.subTest(format=format_name):
                            self.assertEqual(text.count("MENTORING"), 1)
                            self.assertEqual(text.count("Community Lab"), 1)
                            self.assertIn("Mentored developers on data imports.", text)
                            self.assertIn("Example Degree", text)
                            if position == "after-experience":
                                self.assertLess(text.index("EXPERIENCE"), text.index("MENTORING"))
                                self.assertLess(text.index("MENTORING"), text.index("FREELANCE PROJECTS"))
                            else:
                                self.assertLess(text.index("EDUCATION"), text.index("MENTORING"))

    def test_invalid_position_is_rejected(self):
        self.model["layout"]["activities_position"] = "inside-experience"
        with self.assertRaisesRegex(renderer.ResumeError, "activities_position"):
            renderer.validate_model(self.model, self.policy)

    def test_empty_activities_do_not_create_a_heading(self):
        self.model["activities"] = []
        self.model["layout"]["activities_position"] = "after-experience"
        self.assertNotIn("MENTORING", renderer.resume_lines(self.model))


if __name__ == "__main__":
    unittest.main()
