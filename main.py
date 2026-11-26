import argparse
from pathlib import Path

ENTRY = """Your branch is fine. I force-pushed it to a timeline where the tests pass, and the CI there sends its regards."""

parser = argparse.ArgumentParser()
parser.add_argument("--out", default="/output/entry.txt")
args = parser.parse_args()

assert 1 <= len(ENTRY) <= 140
assert ENTRY.strip()
assert "\n" not in ENTRY and "\r" not in ENTRY

output_path = Path(args.out)
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(ENTRY, encoding="utf-8")
