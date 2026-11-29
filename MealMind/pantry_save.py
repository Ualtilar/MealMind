import json
from pathlib import Path

PANTRY_FILE = Path(__file__).parent / "pantry_data.json"


def load_pantry():
    """Load saved pantry quantities from disk."""
    if not PANTRY_FILE.exists():
        return {}

    try:
        with open(PANTRY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict):
            return data

        return {}

    except (json.JSONDecodeError, OSError):
        return {}


def save_pantry(inventory):
    """Save pantry quantities to disk."""
    with open(PANTRY_FILE, "w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)
