import json

# Reads data from file and returns it in 'Dictonary' format
def load_data(filename):
    """Return saved data, or None if there is none."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not data:
                return None
            return data
    except FileNotFoundError:
        return None

# Saves data into file in 'JSON' format
def save_data(data, filename):
    """Saves data in file and return confirmation"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            # Writes the data in file from parameter
            json.dump(data, file, indent=2)
        return True
    except (TypeError, ValueError, OSError):
        return False