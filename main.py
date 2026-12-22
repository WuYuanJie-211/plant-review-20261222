import os

TEXT = "Annual review: meets expectations on misting, fails on watering; my calathea leaves are crisping from your tap water, so you're on a 30-day PIP."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod("/output/entry.txt", 0o644)
