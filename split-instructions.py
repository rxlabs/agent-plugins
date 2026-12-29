import json
import re
import sys
from pathlib import Path

source, destination = map(Path, sys.argv[1:])
instructions = re.sub(r"\n{3,}(?=#)", "\n\n", source.read_text())
intro, *sections = re.split(r"(?m)(?=^##[ \t]+)", instructions)
if not sections:
    sys.exit(f"{source}: expected at least one ## heading")

destination.mkdir()
hooks = []
for number, section in enumerate(sections, 1):
    heading = section.splitlines()[0]
    slug = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
    name = f"{number:02}-{slug}.md"
    if number == 1:
        section = intro + section
    section = section.rstrip("\n") + "\n"
    if len(section) > 10_000:
        sys.exit(f"{heading} exceeds Claude Code's 10,000-character hook limit")
    (destination / name).write_text(section)
    hooks.append(
        {
            "type": "command",
            "command": f'cat "${{CLAUDE_PLUGIN_ROOT}}/instructions/{name}"',
        }
    )

print(json.dumps({"hooks": {"SessionStart": [{"hooks": hooks}]}}, indent=2))
