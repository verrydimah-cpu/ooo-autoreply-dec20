import os

LINE = "I'm out until Monday. If it can wait, it will; if it can't, congratulations — you've just been promoted to owner."

assert 1 <= len(LINE) <= 200
assert LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
