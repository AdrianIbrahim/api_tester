
import json
import yaml
from pathlib import Path


def load_specification(file_path):
    file_path = Path(file_path)

    with open(file_path, "r", encoding="utf-8") as file:

        if file_path.suffix.lower() in [".yaml", ".yml"]:
            return yaml.safe_load(file)

        elif file_path.suffix.lower() == ".json":
            return json.load(file)

        else:
            raise ValueError("Unsupported file format")
