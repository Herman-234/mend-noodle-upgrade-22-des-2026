#!/usr/bin/env python3
"""Write the one-packet noodle upgrade sentence (gate: <=180 chars)."""
import os
from pathlib import Path

LINE = (
    "Sizzle sliced garlic and chili crisp in sesame oil, toss through the "
    "noodles with a beaten egg and lime, then crown with crushed peanuts "
    "and spring onion."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 180 and line.strip()
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
