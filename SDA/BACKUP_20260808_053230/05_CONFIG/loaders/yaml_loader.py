\"\"\"
YAML LOADER - Load cau hinh tu file YAML
\"\"\"

import yaml
from typing import Dict, Any
from pathlib import Path


class YamlLoader:
    @staticmethod
    def load(file_path: str, required: bool = False) -> Dict[str, Any]:
        path = Path(file_path)
        if not path.exists():
            if required:
                raise FileNotFoundError(f"Config file not found: {file_path}")
            return {}
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"Invalid YAML in {file_path}: {e}")
        except Exception as e:
            raise Exception(f"Error loading {file_path}: {e}")
