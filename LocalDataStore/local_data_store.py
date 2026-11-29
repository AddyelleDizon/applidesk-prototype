import json
import os

class LocalDataStore:
    def __init__(self, filepath="AppData.json"):
        self.filepath = filepath

    def load_jobs(self):
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def save_jobs(self, jobs_data):
        temp_path = f"{self.filepath}.tmp"
        with open(temp_path, "w", encoding="utf-8") as temp_file:
            json.dump(jobs_data, temp_file, indent=2)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        os.replace(temp_path, self.filepath)