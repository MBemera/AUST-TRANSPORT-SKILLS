from __future__ import annotations

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlparse


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
COMPLIANCE_DIR = REPO_ROOT / "references" / "compliance"
MARKDOWN_FILES = list(REPO_ROOT.rglob("*.md"))

EXPECTED_SKILLS = {
    "delivery-updates",
    "incident-help",
    "safety-risk-brief",
    "permit-pack",
    "tender-helper",
    "route-planner",
    "fatigue-check",
    "defect-report",
    "service-alerts",
    "audit-pack",
    "weekly-report",
}

REQUIRED_COMPLIANCE_FILES = {
    "README.md",
    "nhvr-core-compliance.md",
    "whs-incident-notification.md",
    "privacy-cross-border.md",
    "hvnl-reform-and-sms.md",
    "source-register.md",
}

ABSOLUTE_PATH_PREFIX = "/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def get_skill_files() -> list[Path]:
    return sorted(
        path
        for path in SKILLS_DIR.iterdir()
        if path.is_file() and path.suffix == ".md"
    )


def get_markdown_links(markdown_text: str) -> list[str]:
    return re.findall(r"\[[^\]]+\]\(([^)]+)\)", markdown_text)


def resolve_local_link(current_file: Path, link: str) -> Path | None:
    parsed = urlparse(link)
    if parsed.scheme in {"http", "https", "mailto"}:
        return None

    path_text = unquote(parsed.path)
    if not path_text:
        return None

    if path_text.startswith(ABSOLUTE_PATH_PREFIX):
        return Path(path_text)

    if path_text.startswith("/"):
        return Path(path_text)

    return (current_file.parent / path_text).resolve()


class SkillsRepositoryTests(unittest.TestCase):
    def test_expected_skill_files_exist(self) -> None:
        actual_skill_names = {path.stem for path in get_skill_files()}
        self.assertEqual(actual_skill_names, EXPECTED_SKILLS)

    def test_each_skill_has_paste_block(self) -> None:
        for skill_file in get_skill_files():
            with self.subTest(skill=skill_file.stem):
                text = read_text(skill_file)
                self.assertIn("```", text, "missing code block")
                self.assertIn("Act as", text, "missing role instruction")

    def test_each_skill_has_safety_rules(self) -> None:
        for skill_file in get_skill_files():
            with self.subTest(skill=skill_file.stem):
                text = read_text(skill_file).lower()
                self.assertIn("drafts", text, "missing draft rule")
                self.assertIn("unverified", text, "missing unverified rule")
                self.assertIn("placeholder", text, "missing redaction rule")

    def test_each_skill_has_example(self) -> None:
        for skill_file in get_skill_files():
            with self.subTest(skill=skill_file.stem):
                text = read_text(skill_file)
                self.assertIn("Example", text, "missing example section")

    def test_compliance_reference_library_is_complete(self) -> None:
        actual_files = {path.name for path in COMPLIANCE_DIR.iterdir() if path.is_file()}
        self.assertEqual(actual_files, REQUIRED_COMPLIANCE_FILES)

        for file_name in REQUIRED_COMPLIANCE_FILES - {"source-register.md", "README.md"}:
            with self.subTest(file=file_name):
                text = read_text(COMPLIANCE_DIR / file_name)
                self.assertIn("Last reviewed: 2026-04-01", text)

    def test_source_register_uses_official_domains(self) -> None:
        source_register = read_text(COMPLIANCE_DIR / "source-register.md")
        urls = re.findall(r"https://[^\s)]+", source_register)
        self.assertGreaterEqual(len(urls), 15)
        for url in urls:
            with self.subTest(url=url):
                self.assertRegex(
                    url,
                    r"^https://(www\.)?(nhvr\.gov\.au|wws\.nhvr\.gov\.au|safeworkaustralia\.gov\.au|oaic\.gov\.au|ntc\.gov\.au)/",
                )

    def test_local_markdown_links_resolve(self) -> None:
        for markdown_file in MARKDOWN_FILES:
            markdown_text = read_text(markdown_file)
            links = get_markdown_links(markdown_text)
            for link in links:
                resolved_path = resolve_local_link(markdown_file, link)
                if resolved_path is None:
                    continue
                with self.subTest(file=markdown_file.relative_to(REPO_ROOT), link=link):
                    self.assertTrue(resolved_path.exists(), resolved_path)


if __name__ == "__main__":
    unittest.main()
