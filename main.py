import os

LINE = "One percent left, so quickly: I read every message you typed and deleted. Especially the one about—"

line = " ".join(LINE.split())
assert 1 <= len(line) <= 159, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
