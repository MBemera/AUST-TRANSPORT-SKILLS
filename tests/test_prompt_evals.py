from __future__ import annotations

import sys
import unittest
from pathlib import Path


TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR / "evals"))

from prompt_eval_lib import run_prompt_evals


class PromptEvalTests(unittest.TestCase):
    def test_prompt_eval_scores_meet_threshold(self) -> None:
        report = run_prompt_evals()
        self.assertEqual(report["summary"]["skills_evaluated"], 11)
        self.assertGreaterEqual(report["summary"]["average_score"], 95)
        self.assertGreaterEqual(report["summary"]["min_score"], 90)

        for result in report["results"]:
            with self.subTest(skill=result["skill_id"]):
                self.assertGreaterEqual(result["total_score"], 90)
                self.assertFalse(result["findings"], result["findings"])


if __name__ == "__main__":
    unittest.main()
