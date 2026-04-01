from __future__ import annotations

import json

from prompt_eval_lib import REPORT_JSON, REPORT_MD, run_prompt_evals


def main() -> int:
    report = run_prompt_evals()
    print(json.dumps(report["summary"], indent=2))
    print(f"json_report={REPORT_JSON}")
    print(f"markdown_report={REPORT_MD}")

    if report["summary"]["min_score"] < 90:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
