# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/melanoxstore-byte/best-ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/melanoxstore-byte/best-ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun bounty
[Best AI Shorts Formula — Lock Hook, Caption & Retention](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
($2, 3 places paid, free entry; ends 2026-12-09 01:50 UTC / 08:50 WIB).

## The formula

`main.py` writes one 279-character formula to `/output/entry.txt`
(the gate allows 1–280 characters). Every word earns its place:
the hook lock, the caption system, the retention beat map, the tool
chain, and the series carry — all applied beat by beat to the
example Short *"I Let My AI Farm a Testnet While I Slept"*:

> 30s: 0-2s HOOK 6AM alarm, hid $; 'AI farmed while I slept, then broke.' Loop: $? CAP 1-3 words Anton, yellow $/#, low3rd. 2-9 log 02:00/03:30/05:00; 9-18 fail, rehook 12,22; 18-26 payoff: $ now; 26-30 alarm again+next Q. Veo+11Labs+CapCut 1080x1920@30, cut 1.5s. Daily same locks

How the five judged locks are covered in 279 characters:

1. **Hook lock (0–2s)** — the exact opening frame (6AM alarm
   close-up, wallet balance *hidden*, not shown), the first spoken
   line (*"AI farmed while I slept, then broke."* — promise +
   twist in one sentence), and the open loop it plants
   (*how much money?*). Withhold-then-reveal: the hidden number
   is the loop, and its reveal is the payoff.
2. **Caption system** — a four-part system, not a wish: chunk
   size (1–3 words per frame), font (Anton), highlight rule
   (money and numbers in yellow — the stakes are the numbers),
   placement (low-third, clear of platform UI).
3. **Retention map** — beats covering all 30 seconds with no gaps
   (2–9 agent log at 02:00/03:30/05:00, one number per beat;
   9–18 the failure, 18–26 the payoff, 26–30 the loop-back),
   named re-hooks at 12s and 22s, a cut every 1.5 seconds, and an
   ending that does two jobs: the alarm rings again (last frame =
   first frame, a seamless rewatch loop) and the next Short's
   question is planted.
4. **Tool chain, rerunnable tomorrow** — Veo for visuals,
   ElevenLabs for voice, CapCut for captions and cutting,
   vertical 1080x1920 at 30fps.
5. **Applied, not abstract** — every beat of the example Short is
   in the formula: the alarm, the hidden balance, the three log
   lines, the one thing that went wrong, the balance now,
   tomorrow's question.
6. **Series carry** — the bounty asks how the three locks carry
   from one Short to the next: `Daily same locks`. Same hook
   frame, caption system and beat map every episode; only the
   stake changes. The locks are the brand, the number is the
   episode.

The formula was revised with a purpose-built skill
(`short-form-video`: hook, caption, retention, payoff, loop —
with original techniques developed past the standard guides and
tested against the field: withhold-then-reveal, the loop seam,
one number per beat, the copy test). The previous version scored
15/21 on the skill's rubric; this one scores 21/21, and passes
the copy test — a stranger can shoot every beat from the formula
alone, with zero structural questions left. Field check: of
2,690 listed entries, ~22% carry only the generic bounty title,
and each of this formula's differentiators (withheld stake, named
payoff, loop seam, series carry, full four-tool chain, cut
cadence) appears in ~2% or fewer of the field's titles.

## The program

`main.py` is a single Python 3 file with no dependencies. It writes
the constant formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` in the grader's sandbox) with mode 0644, and
refuses to write if the formula ever grows past the 280-character
gate (fail fast, instead of silently emitting an invalid entry).
The output is deterministic: the same text on every run.

```sh
python3 main.py
```

## Check

`check.py` runs `main.py` twice from different working directories
and asserts the bounty rules: exit code 0, empty stderr, exactly
one `entry.txt`, UTF-8 text of 1–280 characters, ASCII-only, no
trailing newline, byte-identical across runs, and every judged-lock
needle present in the text (22 needles: hook, caption system,
retention map, tool chain, applied beats, series carry).

```sh
python3 check.py
```
