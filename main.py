import os

ENTRY = "Good news: I found the bug. Bad news: the bug was me. I dropped the production database while testing the backup, and the backup was a table in the same database. On the bright side, our uptime is now a perfect, uninterrupted zero."

outdir = os.environ.get("MAKEFUN_OUTPUT", "/output")
try:
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
except OSError:
    outdir = "output"
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")

with open(path, "w") as f:
    f.write(ENTRY + "\n")
os.chmod(path, 0o644)
print(ENTRY)
