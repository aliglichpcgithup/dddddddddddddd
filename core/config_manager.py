import json
import os

class ConfigManager:
    DEFAULT_CONFIG = {
        "path": os.path.join(os.getcwd(), "AGLauncher_Data"),
        "ram": 4,
        "username": "Player",
        "java_path": "java",
        "version": "1.21.1"
    }

    def __init__(self):
        self.config_path = "config.json"
        self.data = self.load()

    def load(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return {**self.DEFAULT_CONFIG, **json.load(f)}
        return self.DEFAULT_CONFIG

    def save(self, data):
        self.data.update(data)
        with open(self.config_path, 'w') as f:
            json.dump(self.data, f, indent=4)