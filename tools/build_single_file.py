#!/usr/bin/env python3
"""Build docs/usw-single-file.md: the whole USW method in one file.

For agents that cannot open URLs: the user pastes this single file and the
agent has the method, scoring rubric, security checklist, and report format.
The source files stay canonical; regenerate this on every release.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = [
    ("The method (SKILL.md)", "skills/unlimited-skills-workshop/SKILL.md"),
    ("Scoring rubric", "skills/unlimited-skills-workshop/references/scoring-rubric.md"),
    ("Security checklist", "skills/unlimited-skills-workshop/references/security-checklist.md"),
    ("Compatibility matrix", "skills/unlimited-skills-workshop/references/compatibility-matrix.md"),
    ("Composition report format", "templates/composition-report.md"),
    ("Conditions form", "templates/requirements.yaml"),
]


def main():
    out = ["# Unlimited Skills Workshop (USW) — single-file edition",
           "",
           "Paste this whole file to an AI agent that cannot open URLs, and",
           "say: \"Follow Unlimited Skills Workshop. My conditions are: ...\"",
           "Generated from the repository sources; do not edit by hand.",
           ""]
    for title, rel in PARTS:
        out.append(f"\n---\n\n## {title}\n")
        out.append((ROOT / rel).read_text(encoding="utf-8").rstrip())
    target = ROOT / "docs" / "usw-single-file.md"
    target.parent.mkdir(exist_ok=True)
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
