"""Verify policy-driven mobility, literal-email display, master title phrasings, and compact career breaks."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import resume_render as renderer
from pypdf import PdfReader


class ResumePolicyOptionsTest(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "tests/fixtures/resume.json").read_text())
        self.policy = json.loads((ROOT / "config/resume-policy.json").read_text())
        self.profile = yaml.safe_load((ROOT / "tests/fixtures/profile.yaml").read_text())
        self.projects = ROOT / "tests/fixtures/projects"

    def _run_source_check(self, model, profile, directory):
        model_path = Path(directory) / "resume.json"
        profile_path = Path(directory) / "profile.yaml"
        model_path.write_text(json.dumps(model))
        profile_path.write_text(yaml.safe_dump(profile, sort_keys=False))
        proc = subprocess.run(
            [
                "ruby",
                str(ROOT / "scripts/resume_source_check.rb"),
                "--model",
                str(model_path),
                "--profile",
                str(profile_path),
                "--projects",
                str(self.projects),
            ],
            capture_output=True,
            text=True,
        )
        return proc, json.loads(proc.stdout)

    def test_mobility_policy_can_exempt_master_resumes(self):
        model = copy.deepcopy(self.model)
        model["target"]["mode"] = "master"
        model["basics"]["mobility"] = None

        with self.assertRaisesRegex(renderer.ResumeError, "basics.mobility is required"):
            renderer.validate_model(model, self.policy)

        custom_policy = copy.deepcopy(self.policy)
        custom_policy["mobility"]["required_for"] = ["outside-country"]
        renderer.validate_model(model, custom_policy)

    def test_email_address_display_allows_visible_linked_email(self):
        with tempfile.TemporaryDirectory() as temporary:
            model = copy.deepcopy(self.model)
            profile = copy.deepcopy(self.profile)
            email_entry = next(
                item for item in profile["contact"] if item.get("type") == "email"
            )
            profile.setdefault("preferences", {}).setdefault("link_style", {})[
                "email_display"
            ] = "address"

            for contact in model["basics"]["contact"]:
                if contact.get("source_ref") == email_entry["id"]:
                    contact["text"] = email_entry["value"]
                    contact["url"] = email_entry["url"]

            proc, report = self._run_source_check(model, profile, temporary)
            self.assertEqual(proc.returncode, 0, report.get("errors"))
            self.assertTrue(report["valid"])

            # Mismatched visible text is still rejected
            for contact in model["basics"]["contact"]:
                if contact.get("source_ref") == email_entry["id"]:
                    contact["text"] = "Email"
            proc_bad, report_bad = self._run_source_check(model, profile, temporary)
            self.assertNotEqual(proc_bad.returncode, 0)
            self.assertIn("literal confirmed email", " ".join(report_bad["errors"]))

    def test_master_phrasings_accept_confirmed_track_titles(self):
        with tempfile.TemporaryDirectory() as temporary:
            model = copy.deepcopy(self.model)
            profile = copy.deepcopy(self.profile)
            model["target"]["mode"] = "master"
            model["target"]["job_country"] = None
            model["target"]["job_country_code"] = None
            model["target"]["location_scope"] = None
            model["target"]["company"] = None
            model["target"]["role"] = None
            model["basics"]["mobility"] = None
            profile["professional_title"]["master_phrasings"] = [
                "Software Engineer | Enterprise & Integrations"
            ]
            model["basics"]["title"]["text"] = "Software Engineer | Enterprise & Integrations"

            proc, report = self._run_source_check(model, profile, temporary)
            self.assertEqual(proc.returncode, 0, report.get("errors"))
            self.assertTrue(report["valid"])

            model["basics"]["title"]["text"] = "Unconfirmed Title"
            proc_bad, report_bad = self._run_source_check(model, profile, temporary)
            self.assertNotEqual(proc_bad.returncode, 0)
            self.assertIn("master_phrasing", " ".join(report_bad["errors"]))

    def test_compact_one_line_career_break_renders_cleanly(self):
        with tempfile.TemporaryDirectory() as temporary:
            model = copy.deepcopy(self.model)
            model["career_breaks"] = [
                {
                    "label": {"text": "Mandatory National Service", "source_ref": "fixture-break"},
                    "start": {"text": "2022", "source_ref": "fixture-break"},
                    "end": {"text": "2024", "source_ref": "fixture-break"},
                    "details": [],
                }
            ]
            renderer.validate_model(model, self.policy)
            pdf = Path(temporary) / "resume.pdf"
            docx = Path(temporary) / "resume.docx"
            renderer.render_pdf(model, self.policy, pdf)
            renderer.render_docx(model, self.policy, docx)
            pdf_text = "\n".join(page.extract_text() for page in PdfReader(pdf).pages)
            docx_text = renderer.extract_docx(docx)[0]
            self.assertIn("Mandatory National Service | 2022 - 2024", pdf_text)
            self.assertIn("Mandatory National Service | 2022 - 2024", docx_text)


if __name__ == "__main__":
    unittest.main()
