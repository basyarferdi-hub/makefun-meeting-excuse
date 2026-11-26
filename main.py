"""Entry for make.fun bounty: The Funniest Excuse for Skipping a Meeting.

Writes one line (max 200 characters) to entry.txt in the output directory.
The program is deterministic: every run writes exactly the same bytes.
No network access, no external files, no dependencies.
"""

import sys
from pathlib import Path

LINE = (
    "I won't be there: this meeting has been an email in a costume "
    "for three weeks, and I'm not applauding the costume anymore."
)


def output_dir() -> Path:
    """Use /output when it is available (grader), else a local output folder."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write_probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return grader_dir
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local


def main() -> None:
    assert len(LINE) <= 200, "line exceeds the 200 character limit"
    assert "\n" not in LINE, "entry must be a single line"
    if len(sys.argv) > 1:
        # Optional explicit target, used for local testing only.
        target = Path(sys.argv[1])
        target.parent.mkdir(parents=True, exist_ok=True)
    else:
        target = output_dir() / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
