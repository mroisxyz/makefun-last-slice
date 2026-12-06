import os

ENTRY = (
    "You closed the lid on me two days ago. I'd say I'm hurt, but honestly: "
    "this is the longest anyone has committed to me all year."
)

ENTRY = ENTRY.strip()
assert 0 < len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
    fh.write(ENTRY.encode("utf-8"))
