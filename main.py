"""The Honest Excuse — one-line entry writer (stdlib only)."""

import os

LINE = (
    "Sorry — I did the easy parts first to feel productive, "
    "then met the actual work at 11:47 p.m., and neither of us was ready."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
