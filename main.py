# Vibe Check — one-line entry: writes the entry line to /output/entry.txt.
import os

ENTRY = "My codebase gives off 'haunted group project' energy: nine abandoned branches, one file named final_v2_REAL.py carrying production, and comments that apologize to whoever reads them next."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
