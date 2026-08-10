\"\"\"
JSON LOADER - Load cau hinh tu file JSON
\"\"\"

import json
from typing import Dict, Any
from pathlib import Path


class JsonLoader:
    @staticmethod
    def load(file_path: str, required: bool = False) -> Dict[str, Any]:
        path = Path(file_path)
        if not path.exists():
            if required:
                raise FileNotFoundError(f"Config file not found: {file_path}")
            return {}
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in {file_path}: {e}")
        except Exception as e:
            raise Exception(f"Error loading {file_path}: {e}")
