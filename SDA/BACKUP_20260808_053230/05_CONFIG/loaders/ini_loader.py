\"\"\"
INI LOADER - Load cau hinh tu file INI
\"\"\"

import configparser
from typing import Dict, Any
from pathlib import Path


class IniLoader:
    @staticmethod
    def load(file_path: str, required: bool = False) -> Dict[str, Any]:
        path = Path(file_path)
        if not path.exists():
            if required:
                raise FileNotFoundError(f"Config file not found: {file_path}")
            return {}
        try:
            parser = configparser.ConfigParser()
            parser.read(path)
            config = {}
            for section in parser.sections():
                config[section] = {}
                for key, value in parser.items(section):
                    config[section][key] = IniLoader._convert_value(value)
            return config
        except Exception as e:
            raise Exception(f"Error loading {file_path}: {e}")
    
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
        return value
