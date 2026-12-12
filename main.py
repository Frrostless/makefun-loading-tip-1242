import os

# Loading screen tip entry: writes one tip line to entry.txt.

ENTRY = 'Tip: call your mother back before she upgrades from "just checking in" to a wellness check with your landlord.'

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
