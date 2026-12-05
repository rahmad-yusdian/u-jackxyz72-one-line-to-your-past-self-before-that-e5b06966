# Entry for make.fun's "One Line to Your Past Self Before That Trade" bounty.
# This program writes one original line of advice to the entrant's past self,
# moments before a specific trade they regret. The output is deterministic:
# the same line is written on every run.
import os

ENTRY = (
    "Past me, step away from the 100x long at 3 a.m. — that green candle "
    "is bait, the liquidation is the trap, and rent is due Monday."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# a single line, not only white space, addressed to the entrant's past
# self before a specific trade.
if "\n" in ENTRY or "\r" in ENTRY:
    raise SystemExit("Entry must be a single line.")
if not ENTRY.strip():
    raise SystemExit("Entry must not be only white space.")
if not 1 <= len(ENTRY) <= 140:
    raise SystemExit(f"Entry must be 1 to 140 characters, got {len(ENTRY)}.")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote entry.txt ({len(ENTRY)} chars).")
