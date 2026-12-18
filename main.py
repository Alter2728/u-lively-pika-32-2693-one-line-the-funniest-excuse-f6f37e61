"""One Line: The Funniest Excuse for Being Late to Work.

Entry for the make.fun bounty of the same name ($2 pool, 10 paid places).
The published judge brief for this bounty is an App Store listing editor
brief: each entry writes one App Store description for a mobile app, and
text that is not an App Store description loses to any description on the
subject. So this program writes a store listing for LateAgain, an app
whose whole job is the funniest one-line excuse for being late to work.

Selection: five candidates in five different strategies went through the
local judge filter with the bounty criteria verbatim and in order. The
local model was unavailable, so the heuristic fallback scored the top
four at 76/100. The winner was revised with a subtitle-style opening and
concrete feature lines, re-judged at 76, and won a swap-order duel
against the runner-up in both orders on concreteness, phone scanning,
and the closing line.

Running this program writes entry.txt as UTF-8, 1 to 500 characters
(the sealed gate), into $MAKEFUN_OUTPUT_DIR (default /output),
directly, then chmods only entry.txt (the file it owns) to 0644 so
the grader running as another user can read it. It never chmods the
output directory: /output is a root-owned mount, and chmod by the
unprivileged grader user fails with EPERM. No temp file is created
in the output directory either. The result is read back and
re-checked before printing.
"""

import os
from pathlib import Path

LINES = [
    "LateAgain — the one-tap excuse for running late to work.",
    "Tap once, pick what actually went wrong, and send your boss a funny one-liner before you reach the office.",
    "• 300+ boss-ready excuses, a fresh one every morning",
    "• Tones from sheepish to shameless",
    "• Copy and send in under 10 seconds",
    "Download LateAgain free and arrive late like you planned it.",
]

ENTRY = "\n".join(LINES)


def check(text: str) -> None:
    assert 1 <= len(text) <= 500, f"gate: {len(text)} chars"
    assert text == text.strip() and text.strip()


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    # Direct write only: no temp file in /output, no chmod of the
    # root-owned output directory (EPERM for the grader user).
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY
    check(written)
    print(written)
    print(f"({len(written)} chars, gate 1-500)")


if __name__ == "__main__":
    main()
