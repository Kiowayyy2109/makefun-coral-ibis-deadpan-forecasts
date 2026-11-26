import os

LINE = "Tonight in Grumblewick: rain falling upwards at 12 miles an hour, a 70% chance of Tuesday, and fog so thick the lighthouse filed a complaint."

LIMIT = 160
if len(LINE) != 141 or len(LINE) > LIMIT:
    raise SystemExit(f"forecast line must be 141 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
