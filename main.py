"""The Pettiest Line — a make.fun program/v1 entry.

Writes a single crafted line to ``entry.txt`` inside the output directory
the grader mounts (``MAKEFUN_OUTPUT_DIR``, which is ``/output`` in the
sandbox; a local run can point it at any directory instead).

The line is fixed and deterministic: every run writes the exact same
bytes, so repeated grading runs produce byte-identical output.
"""

import os
from pathlib import Path

# The entry: one line, 140 characters at most, naming the pettiest thing a
# piece of software has ever done to a person. A password manager that
# invents a password and then rejects its own creation — a small, concrete,
# self-inflicted betrayal, told in a single breath.
LINE = (
    "My password manager generated a 32-character password, "
    "then refused to save it because it was too long."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # No trailing newline: the file holds exactly the line, nothing else.
    target.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
