import json
def load_sessions():
    try:
        with open("sessions.json") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
def save_sessions(sessions):
    with open("sessions.json", "w") as f:
        json.dump(sessions, f, indent=2)

    