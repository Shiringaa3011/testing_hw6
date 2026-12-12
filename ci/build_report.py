"""Собирает markdown-отчёт из вывода анализаторов (фактическая часть)."""

import sys
from pathlib import Path

ICONS = {"success": "passed", "failure": "failed"}


def parse_outcomes(raw: str) -> dict[str, str]:
    pairs = (item.split("=", 1) for item in raw.split(",") if "=" in item)
    return {k.strip(): v.strip() for k, v in pairs}


def build(report_dir: Path, outcomes: dict[str, str]) -> str:
    lines = ["# Static analysis report", "", "| Step | Result |", "|---|---|"]
    for name, outcome in outcomes.items():
        lines.append(f"| {name} | {ICONS.get(outcome, outcome)} |")
    for name in outcomes:
        log = report_dir / f"{name}.txt"
        text = log.read_text(encoding="utf-8") if log.exists() else "(no output)"
        lines += ["", f"## {name}", "", "```text", text.rstrip(), "```"]
    return "\n".join(lines) + "\n"


def main() -> None:
    import os

    report_dir, out_file = Path(sys.argv[1]), Path(sys.argv[2])
    outcomes = parse_outcomes(os.environ.get("OUTCOMES", ""))
    content = build(report_dir, outcomes)
    out_file.write_text(content, encoding="utf-8")
    print(content)


if __name__ == "__main__":
    main()