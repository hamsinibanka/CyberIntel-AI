
import json
from pathlib import Path

HISTORY_FILE = Path("chat_history.json")

def load_history():
    if HISTORY_FILE.exists():
        try:
            return json.loads(
                HISTORY_FILE.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError):
            return []

    return []

def save_history(messages):
    HISTORY_FILE.write_text(
        json.dumps(messages, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

def clear_history():
    save_history([])
