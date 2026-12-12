import os

# Loading screen tip entry: writes one tip line to entry.txt.

ENTRY = "Tip: buy the plunger before you need it; future you is already standing there, bargaining with a toilet."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
