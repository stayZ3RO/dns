"""Check that each phase directory has a link in all three project indexes."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
phases = {p for p in (root / "docs").glob("phase-*") if p.is_dir()}
indexes = ("README.md", "ROADMAP.md", "docs/README.md")
if not phases:
    sys.exit("No phase directories found")

missing = []
for name in indexes:
    page = root / name
    targets = {
        (page.parent / path).resolve()
        for path in re.findall(r"\[[^\]\n]*\]\(([^ )#]+)(?:#[^ )]*)?\)", page.read_text())
        if ":" not in path and not path.startswith("/")
    }
    for phase in sorted(phases - targets):
        missing.append(f"{name}: missing link to {phase.relative_to(root)}")
if missing:
    sys.exit("\n".join(missing))
print(f"{len(phases)} phases listed in {len(indexes)} index files.")
