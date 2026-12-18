"""Reproduce the two downloads from the canonical skill using Python 3.9+."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "magi"
FILES = ("SKILL.md", "agents/openai.yaml", "LICENSE.txt")


def build():
    if (SKILL / "LICENSE.txt").read_bytes() != (ROOT / "LICENSE").read_bytes():
        raise SystemExit("Skill license and repository license differ.")
    source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    header, separator, prompt = source.partition("\n---\n")
    if not separator or not header.startswith("---\nname: magi\ndescription: ") or not prompt.strip():
        raise SystemExit("Unexpected frontmatter or missing prompt.")
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for path in FILES:
            entry = ZipInfo(f"magi/{path}")  # Fixed timestamp, uncompressed for reproducibility.
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (SKILL / path).read_bytes())
    return {"magi.zip": buffer.getvalue(), "magi.txt": prompt.strip().encode("utf-8") + b"\n"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if a download is missing or stale")
    args = parser.parse_args()
    for filename, content in build().items():
        target = ROOT / "downloads" / filename
        if args.check:
            if not target.is_file() or target.read_bytes() != content:
                raise SystemExit(f"Run python3 scripts/package.py to regenerate {filename}")
            print(f"OK {filename}")
        else:
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(content)
            print(f"Wrote {filename}")


if __name__ == "__main__":
    main()
