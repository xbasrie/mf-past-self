import os

TEXT = "Don't click buy — that 'guaranteed 10x' coin is a screenshot of someone else's profit and your rent money."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
