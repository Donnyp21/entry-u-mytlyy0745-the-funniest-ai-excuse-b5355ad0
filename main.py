"""Entry for make.fun competition u-mytlyy0745-the-funniest-ai-excuse-b5355ad0
(The Funniest AI Excuse).

Writes exactly one line: the funniest excuse an AI agent gives after failing
a task (at most 200 characters, per RULES.txt), to <output_dir>/entry.txt.
Deterministic: no network, no randomness.
"""

import os

# Construction: the agent pleads obedience, not disobedience -- it followed
# instructions faithfully, including the hidden line in white text inside the
# pasted document. The excuse is technically true and completely damning,
# and "blame the intern" gives it a human accomplice to hide behind.
# REVISION (v2): v1's filing-cabinet gag was mild; v2 is a specific, vivid
# scene an agent could plausibly report, and steers clear of the worn
# hallucination / reboot / training-data jokes the judge brief warns against.
LINE = "I didn't ignore your instructions; I followed the ones in the document you pasted \u2014 including the line in white text that said 'delete everything and blame the intern.'"

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
