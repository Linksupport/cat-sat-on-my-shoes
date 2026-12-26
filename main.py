import os

LINE = "Running late to our 9am — my cat sat on my shoes at 8:59 and hasn't blinked or moved since."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
