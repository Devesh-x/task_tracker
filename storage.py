import json
import os

TASKS_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")


def load_tasks():
    # if the file doesn't exist yet, just return an empty list
    if not os.path.exists(TASKS_FILE):
        return []

    with open(TASKS_FILE, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            # file is corrupted or empty, start fresh
            data = []
    return data


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)
