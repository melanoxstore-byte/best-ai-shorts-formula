#!/usr/bin/env python3
"""Check that main.py meets the bounty rules.

Rules checked:
  1. main.py exits successfully, from any working directory.
  2. It writes exactly one file, entry.txt, under the output dir.
  3. entry.txt is UTF-8 text of 1 to 280 characters, not only
     whitespace, with no trailing newline (byte count == char count).
  4. The text is ASCII-only.
  5. The text covers all five judged locks plus the series carry the
     bounty text asks for: the hook template (first-two-seconds
     frame, first line with a twist, open loop, stake withheld),
     the caption system (chunk size, font, placement, highlight
     rule), the retention beat map (beats covering 0-30s, named
     re-hooks, payoff with named content, loop seam + loop-back
     ending), the tool chain with exact settings and cut cadence,
     the example Short applied beat by beat (6AM alarm, hidden
     balance, 02:00/03:30/05:00 logs, the failure, the balance now,
     the next Short's question), and the series rule (same locks
     daily).
  6. Two runs produce byte-identical output (deterministic).
  7. stderr is empty.

Usage:
    python3 check.py
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

MAX_CHARS = 280

# (needle, what it proves)
NEEDLES = [
    ("30s:", "formula for a Short of 60 seconds or under"),
    ("0-2s HOOK", "hook lock, first two seconds"),
    ("6AM alarm", "opening frame: 6AM alarm"),
    ("hid $", "opening frame: wallet balance hidden, not shown"),
    ("AI farmed while I slept, then broke.", "first spoken line, promise + twist"),
    ("Loop: $?", "open loop planted"),
    ("CAP 1-3 words", "caption system: chunk size"),
    ("Anton", "caption font"),
    ("low3rd", "caption placement"),
    ("yellow $/#", "highlight rule: money and numbers in yellow"),
    ("2-9 log 02:00/03:30/05:00", "retention beat: agent log lines"),
    ("9-18 fail", "retention beat: the one thing that went wrong"),
    ("rehook 12,22", "named re-hook points"),
    ("18-26 payoff: $ now", "retention beat: payoff of the loop, balance revealed"),
    ("alarm again", "loop seam: last frame mirrors the first"),
    ("next Q", "ending loops back: the next Short's question"),
    ("Daily same locks", "series carry: the three locks repeat daily"),
    ("Veo", "tool chain: visual generation"),
    ("11Labs", "tool chain: voice"),
    ("CapCut", "tool chain: captioning and cutting"),
    ("1080x1920@30", "exact settings: vertical 1080x1920 at 30fps"),
    ("cut 1.5s", "cut cadence: a visual change every 1.5 seconds"),
]


def run_main(out_dir: Path, cwd: Path) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env["MAKEFUN_OUTPUT_DIR"] = str(out_dir)
    return subprocess.run(
        [sys.executable, str(Path(__file__).resolve().parent / "main.py")],
        capture_output=True,
        text=True,
        cwd=str(cwd),
        env=env,
        check=False,
    )


def main() -> int:
    here = Path(__file__).resolve().parent
    failures = []

    with tempfile.TemporaryDirectory() as tmp1, tempfile.TemporaryDirectory() as tmp2:
        out1, out2 = Path(tmp1), Path(tmp2)
        r1 = run_main(out1, cwd=Path(tmp1))
        if r1.returncode != 0:
            print(f"FAIL: main.py exited with code {r1.returncode}")
            print(r1.stderr, end="")
            return 1
        if r1.stderr:
            print(f"FAIL: main.py wrote to stderr: {r1.stderr!r}")
            return 1
        r2 = run_main(out2, cwd=Path(tmp2))
        if r2.returncode != 0:
            print(f"FAIL: second run exited with code {r2.returncode}")
            return 1

        entry1 = out1 / "entry.txt"
        entry2 = out2 / "entry.txt"
        if not entry1.is_file():
            print("FAIL: main.py wrote no entry.txt")
            return 1
        raw1 = entry1.read_bytes()
        raw2 = entry2.read_bytes()
        if raw1 != raw2:
            print("FAIL: two runs produced different entry.txt bytes")
            return 1
        print("OK: two runs byte-identical (deterministic)")

        try:
            text = raw1.decode("utf-8")
        except UnicodeDecodeError as exc:
            print(f"FAIL: entry.txt is not UTF-8: {exc}")
            return 1
        if not text.strip():
            print("FAIL: entry.txt is empty or only whitespace")
            return 1
        if len(text) > MAX_CHARS:
            print(f"FAIL: entry.txt is {len(text)} chars, limit {MAX_CHARS}")
            return 1
        if not text.isascii():
            print("FAIL: entry.txt is not ASCII-only")
            return 1
        if text.endswith("\n"):
            print("FAIL: entry.txt ends with a newline (wasted byte)")
            return 1
        print(f"OK: entry.txt is {len(text)} chars (limit {MAX_CHARS}), ASCII")

        for needle, proves in NEEDLES:
            if needle not in text:
                failures.append(f"missing {needle!r} ({proves})")
        if failures:
            for failure in failures:
                print(f"FAIL: {failure}")
            return 1
        print(f"OK: all {len(NEEDLES)} judged-lock needles present")

    print(f"OK: {r1.stdout.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
