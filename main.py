#!/usr/bin/env python3
"""One sentence that fixes coding agents.

Writes a paste-ready system-prompt line to entry.txt inside the output
directory given by OUTPUT_DIR (default /output). Standard library only,
no network, no secrets. The output directory itself is never removed or
recreated -- files are only written inside it.
"""

import os

LINE = (
    "Never say done until you have run the tests and quoted the failing "
    "line you fixed; a change with no test run is not finished."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE.strip()) <= 200, "line must be 1-200 chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
