import os

# Intent: the user's whole trip ends while the agent's only progress is
# locating one button, so the scale gap carries the deadpan punchline.
LINE = "Day three of the five-minute task: your flight landed and your hotel checked you out; I've found the button."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(LINE + "\n")
