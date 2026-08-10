\"\"\"
CONFIG LOADER - Load cau hinh tu nhieu nguon
\"\"\"

import os
import json
import yaml
import configparser
from typing import Dict, Any, Optional
from pathlib import Path
from dotenv import load_dotenv


class ConfigLoader:
    @staticmethod
    def load_env(env_file: str = '.env') -> Dict[str, Any]:
        config = {}
        env_path = Path(env_file)
        if not env_path.exists():
            for parent in [Path('.'), Path('..')]:
                temp_path = parent / env_file
                if temp_path.exists():
                    env_path = temp_path
                    break
        if env_path.exists():
            load_dotenv(env_path)
        for key, value in os.environ.items():
            if key.startswith('SDA_'):
                config[key[4:].lower().replace('_', '.')] = value
            if key in ['DATABASE_URL', 'REDIS_URL', 'SECRET_KEY']:
                config[key.lower()] = value
        return config
    
    @staticmethod
    def load_json(file_path: str) -> Dict[str, Any]:
        config = {}
        path = Path(file_path)
        if path.exists():
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
            except Exception as e:
                print(f"Error loading JSON config: {e}")
        return config
    
    @staticmethod
    def load_yaml(file_path: str) -> Dict[str, Any]:
        config = {}
        path = Path(file_path)
        if path.exists():
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    config = yaml.safe_load(f) or {}
            except Exception as e:
                print(f"Error loading YAML config: {e}")
        return config
    
    @staticmethod
    def load_ini(file_path: str) -> Dict[str, Any]:
        config = {}
        path = Path(file_path)
        if path.exists():
            try:
                parser = configparser.ConfigParser()
                parser.read(path)
                for section in parser.sections():
                    config[section] = dict(parser.items(section))
            except Exception as e:
                print(f"Error loading INI config: {e}")
        return config
    
    @staticmethod
    def load_environment(env: str) -> Dict[str, Any]:
        config = {}
        env_file = f"environments/{env}.py"
        if os.path.exists(env_file):
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location(env, env_file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                if hasattr(module, 'config'):
                    config = module.config
            except Exception as e:
                print(f"Error loading environment config: {e}")
        return config
