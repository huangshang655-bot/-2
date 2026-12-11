"""Write the honest restart popup line."""
from pathlib import Path

LINE = "Restart required: your update is ready, your unsaved work is a hostage, and 'Later' just reschedules this ambush for your presentation."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
