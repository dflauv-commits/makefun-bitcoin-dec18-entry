from pathlib import Path

PRICE = 49420
REASON = "quarterly options expiry max pain near $49,500 pins spot as dealer hedging fades into settlement"
LINE = f"Bitcoin closes Friday, Dec 18 at ${PRICE:,}: {REASON}."
def emit() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + chr(10), encoding="utf-8")


if __name__ == "__main__":
    emit()
