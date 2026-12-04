
import os
import json
from datetime import datetime, timezone


def save_api(results, file_path):

    directory = os.path.dirname(file_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    # Load existing history
    history = []

    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    # Add new monitoring record
    history.append({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "apis": results
    })

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    return True
