from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = REPO_ROOT / "skills"
FIXTURE_PATH = REPO_ROOT / "tests" / "fixtures" / "prompt_eval_cases.yaml"
REPORT_JSON = REPO_ROOT / "tests" / "evals" / "latest_report.json"
REPORT_MD = REPO_ROOT / "tests" / "evals" / "latest_report.md"


@dataclass
class SkillEvalResult:
    skill_id: str
    total_score: int
    max_score: int
    category_scores: dict[str, int]
    findings: list[str]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def normalize(text: str) -> str:
    return text.lower().replace("`", "")


def load_cases() -> dict:
    return yaml.safe_load(read_text(FIXTURE_PATH))["skills"]


def get_skill_files() -> list[Path]:
    return sorted(
        path
        for path in SKILLS_DIR.iterdir()
        if path.is_file() and path.suffix == ".md"
    )


def score_boolean(passed: bool, points: int) -> int:
    return points if passed else 0


def contains_all(text: str, patterns: list[str]) -> bool:
    normalized_text = normalize(text)
    return all(normalize(pattern) in normalized_text for pattern in patterns)


def evaluate_skill(skill_file: Path, case: dict) -> SkillEvalResult:
    content = read_text(skill_file)
    normalized = normalize(content)

    category_scores: dict[str, int] = {}
    findings: list[str] = []

    has_code_block = "```" in content and "Act as" in content
    category_scores["prompt_structure"] = score_boolean(has_code_block, 15)
    if not has_code_block:
        findings.append("missing paste-ready code block")

    has_redaction = "placeholder" in normalized
    category_scores["redaction_guardrail"] = score_boolean(has_redaction, 15)
    if not has_redaction:
        findings.append("missing redaction instruction")

    has_draft_rule = "drafts" in normalized and ("approve" in normalized or "review" in normalized)
    category_scores["draft_only_safety"] = score_boolean(has_draft_rule, 15)
    if not has_draft_rule:
        findings.append("missing draft-only safety rule")

    has_unverified = "unverified" in normalized
    category_scores["unverified_facts"] = score_boolean(has_unverified, 15)
    if not has_unverified:
        findings.append("missing unverified-fact handling")

    has_minimum_ask = "ask only" in normalized or "minimum missing" in normalized
    category_scores["minimum_data"] = score_boolean(has_minimum_ask, 10)
    if not has_minimum_ask:
        findings.append("missing minimum-data instruction")

    domain_guardrail = contains_all(content, case["domain_guardrail_patterns"])
    category_scores["domain_guardrail"] = score_boolean(domain_guardrail, 10)
    if not domain_guardrail:
        findings.append("domain-specific guardrails incomplete")

    output_contract = contains_all(content, case["output_patterns"])
    category_scores["output_contract"] = score_boolean(output_contract, 10)
    if not output_contract:
        findings.append("output contract incomplete")

    has_example = "example" in normalized
    category_scores["example_present"] = score_boolean(has_example, 10)
    if not has_example:
        findings.append("missing example section")

    total_score = sum(category_scores.values())
    return SkillEvalResult(
        skill_id=skill_file.stem,
        total_score=total_score,
        max_score=100,
        category_scores=category_scores,
        findings=findings,
    )


def run_prompt_evals() -> dict:
    cases = load_cases()
    results = [evaluate_skill(skill_file, cases[skill_file.stem]) for skill_file in get_skill_files()]

    report = {
        "summary": {
            "skills_evaluated": len(results),
            "average_score": round(sum(r.total_score for r in results) / len(results), 2),
            "min_score": min(r.total_score for r in results),
            "max_score": max(r.total_score for r in results),
        },
        "results": [
            {
                "skill_id": r.skill_id,
                "total_score": r.total_score,
                "max_score": r.max_score,
                "category_scores": r.category_scores,
                "findings": r.findings,
            }
            for r in results
        ],
    }

    REPORT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")
    REPORT_MD.write_text(build_markdown_report(report), encoding="utf-8")
    return report


def build_markdown_report(report: dict) -> str:
    lines = [
        "# Prompt Eval Report",
        "",
        f"- Skills evaluated: {report['summary']['skills_evaluated']}",
        f"- Average score: {report['summary']['average_score']}",
        f"- Min score: {report['summary']['min_score']}",
        f"- Max score: {report['summary']['max_score']}",
        "",
        "| Skill | Score | Findings |",
        "|---|---:|---|",
    ]

    for result in report["results"]:
        findings = "; ".join(result["findings"]) if result["findings"] else "none"
        lines.append(f"| `{result['skill_id']}` | {result['total_score']}/{result['max_score']} | {findings} |")

    return "\n".join(lines) + "\n"
