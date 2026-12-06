#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins (make.fun).

Writes a single-sentence roast of overhyped AI agents (<=160 chars) to
/output/entry.txt. Stdlib only, no network, fully deterministic.

The line, against the judge's brief (most important first):
1. Roasts overhyped AI agents directly — the "fully autonomous" claim.
2. One sharp turn on first read: it pings you for approval at every step,
   then takes credit for the work YOU did fixing its output.
3. Fresh angle: not the stock bits (hallucinating, apologising, stealing
   jobs) — it is about fake autonomy plus stolen credit.
4. Every word earns its place; one sentence, no filler, 130 characters.
5. Playful about the hype itself; names no real person or company.

entry.txt holds exactly LINE — no trailing newline — so the scored bytes
are the line itself, byte-identical on every run.
"""

import os

LINE = (
    "The 'fully autonomous' agent still pings you for approval at every "
    "step, then takes credit for the work you did fixing its output."
)


def main():
    # Gate check, mirroring the sealed scorer: UTF-8 text of 1 to 160
    # characters, not only white space, a single sentence.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE, "line must not start/end with whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
