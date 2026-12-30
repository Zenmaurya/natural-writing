"""Check the skill header, the before/after examples, and local links. Standard library only."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = re.compile(
    r"fast-paced|landscape|crucial|robust|serves as|not just|experts|highlighting"
    r"|digital yug|mahatvapurn|na keval|sunishchit|perfect combination"
    r"|सुनिश्चित|क्षमाप्रार्थी|कुशल होंगे",
    re.I,
)
errors = []


def numbers(text):
    return sorted(re.findall(r"\d[\d,]*", text))


skill = (ROOT / "skills/natural-writing/SKILL.md").read_text(encoding="utf-8")
header = re.match(r"---\nname: natural-writing\ndescription: (.+)\n---\n", skill)
if not header or len(header[1]) > 1024:
    errors.append("SKILL.md: header is missing, malformed or its description is over 1024 characters")

examples = (ROOT / "examples/before-after.md").read_text(encoding="utf-8").split("\n## ")[1:]
if not examples:
    errors.append("before-after.md: no examples found")
for example in examples:
    title = example.splitlines()[0]
    before, found, after = example.partition("### After")
    if not found:
        errors.append(f"{title}: no '### After' section")
        continue
    before = before.partition("### Before")[2]
    if numbers(before) != numbers(after):
        errors.append(f"{title}: numbers changed")
    if hit := PATTERNS.search(after):
        errors.append(f"{title}: AI pattern left in: {hit[0]}")

for page in ROOT.rglob("*.md"):
    for link in re.findall(r"\]\((?!https?://|#)([^)#]+)", page.read_text(encoding="utf-8")):
        if not (page.parent / link).exists():
            errors.append(f"{page.relative_to(ROOT)}: broken link {link}")

print("\n".join(errors) or f"OK: header, {len(examples)} examples, local links")
sys.exit(bool(errors))
