\"\"\"
ENV LOADER - Load cau hinh tu environment variables
\"\"\"

import os
from typing import Dict, Any
from pathlib import Path
from dotenv import load_dotenv


class EnvLoader:
    @staticmethod
    def load(file_path: str = '.env') -> Dict[str, Any]:
        env_file = Path(file_path)
        if not env_file.exists():
            parent_path = Path('..') / file_path
            if parent_path.exists():
                env_file = parent_path
        if env_file.exists():
            load_dotenv(env_file)
        config = {}
        for key, value in os.environ.items():
            if key.startswith('SDA_'):
                config[key[4:].lower()] = EnvLoader._convert_value(value)
        return config
    
    @staticmethod
    def _convert_value(value: str) -> Any:
        if value.lower() in ['true', 'yes', 'on', '1']:
            return True
        if value.lower() in ['false', 'no', 'off', '0']:
            return False
        try:
            if '.' in value:
                return float(value)
            return int(value)
        except ValueError:
            pass
        if ',' in value and not value.startswith('{'):
            return [item.strip() for item in value.split(',')]
        if value.startswith('{') and value.endswith('}'):
            try:
                import json
                return json.loads(value)
            except:
                pass
        return value
