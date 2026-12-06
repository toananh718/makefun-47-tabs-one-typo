from pathlib import Path

LINE = "I opened 47 tabs to fix one typo because the typo was a symptom, and I had to rule out 46 other causes before changing a single character."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
