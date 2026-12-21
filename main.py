import os

LINE = "Sorry, I thought the 6:30 alarm was my neighbor's, so I lay there judging him for sleeping through it."

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
