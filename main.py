import os

ENTRY = "Today I tested the backup, found the bug, and dropped the production database. The bug was me, the backup was a table in that same database, and our uptime is now a perfect, uninterrupted zero. Best reliability score we have ever had."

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
