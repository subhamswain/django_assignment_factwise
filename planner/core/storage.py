import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db")


def _get_file_path(filename):
    return os.path.join(DB_PATH, filename)


def read_data(filename):
    os.makedirs(DB_PATH, exist_ok=True)

    path = _get_file_path(filename)

    if not os.path.exists(path):
        return []

    try:
        with open(path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def write_data(filename, data):
    os.makedirs(DB_PATH, exist_ok=True)

    path = _get_file_path(filename)

    with open(path, "w") as f:
        json.dump(data, f, indent=2)