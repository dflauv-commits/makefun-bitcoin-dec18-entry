import os

ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $49,420: quarterly options expiry "
    "max pain near $49,500 pins spot as dealer hedging fades into settlement."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
