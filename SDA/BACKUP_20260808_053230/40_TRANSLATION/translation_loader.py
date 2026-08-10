\"\"\"
TRANSLATION LOADER - Load dich thuật
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json
import yaml
import os
from pathlib import Path


class TranslationLoader:
    \"\"\"Loader bản dịch\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._loaders = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_loaders()
        self._initialized = True
        self.logger.info("TranslationLoader initialized")
        return True
    
    def _load_loaders(self):
        \"\"\"Tải loaders\"\"\"
        self._loaders = {
            'json': self._load_json,
            'yaml': self._load_yaml,
            'yml': self._load_yaml,
            'po': self._load_po,
            'txt': self._load_txt
        }
    
    def load_file(self, file_path: str) -> Dict[str, str]:
        \"\"\"Load file dịch\"\"\"
        if not os.path.exists(file_path):
            self.logger.error(f"File not found: {file_path}")
            return {}
        
        ext = Path(file_path).suffix[1:].lower()
        loader = self._loaders.get(ext)
        
        if not loader:
            self.logger.error(f"Unsupported extension: {ext}")
            return {}
        
        return loader(file_path)
    
    def load_directory(self, directory: str) -> Dict[str, Dict[str, str]]:
        \"\"\"Load thư mục dịch\"\"\"
        result = {}
        
        if not os.path.exists(directory):
            return result
        
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith(('.json', '.yaml', '.yml', '.po', '.txt')):
                    file_path = os.path.join(root, file)
                    lang = os.path.basename(root)
                    translations = self.load_file(file_path)
                    
                    if lang not in result:
                        result[lang] = {}
                    
                    result[lang].update(translations)
        
        return result
    
    def _load_json(self, file_path: str) -> Dict[str, str]:
        \"\"\"Load JSON\"\"\"
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            self.logger.error(f"Failed to load JSON: {e}")
            return {}
    
    def _load_yaml(self, file_path: str) -> Dict[str, str]:
        \"\"\"Load YAML\"\"\"
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f) or {}
        except Exception as e:
            self.logger.error(f"Failed to load YAML: {e}")
            return {}
    
    def _load_po(self, file_path: str) -> Dict[str, str]:
        \"\"\"Load PO file\"\"\"
        translations = {}
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Parse PO format (simplified)
                import re
                pattern = r'msgid\s+"(.*?)"\s+msgstr\s+"(.*?)"'
                matches = re.findall(pattern, content, re.DOTALL)
                for msgid, msgstr in matches:
                    translations[msgid] = msgstr
        except Exception as e:
            self.logger.error(f"Failed to load PO: {e}")
        
        return translations
    
    def _load_txt(self, file_path: str) -> Dict[str, str]:
        \"\"\"Load TXT file\"\"\"
        translations = {}
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    if '=' in line:
                        key, value = line.strip().split('=', 1)
                        translations[key.strip()] = value.strip()
        except Exception as e:
            self.logger.error(f"Failed to load TXT: {e}")
        
        return translations
