import os

LINE = "Out of office: prompt 10,001 asked me to make it pop and stay humble, so I popped — try again when the toaster unionizes."

assert 1 <= len(LINE) <= 160
assert LINE.strip()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
