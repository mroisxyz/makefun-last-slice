import os

ENTRY = (
    "You ate eleven slices and left the box open on the couch. I'm not leftover pizza. "
    "I'm a witness."
)

ENTRY = ENTRY.strip()
assert 0 < len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
    fh.write(ENTRY.encode("utf-8"))
