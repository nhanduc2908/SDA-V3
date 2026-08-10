\"\"\"
LANGUAGE MANAGER - Quan ly ngon ngu
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class LanguageManager:
    \"\"\"Quản lý ngôn ngữ\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._languages = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_languages()
        self._initialized = True
        self.logger.info("LanguageManager initialized")
        return True
    
    def _load_default_languages(self):
        \"\"\"Tải ngôn ngữ mặc định\"\"\"
        self._languages = {
            'vi': {
                'name': 'Tiếng Việt',
                'english_name': 'Vietnamese',
                'code': 'vi',
                'direction': 'ltr',
                'is_active': True,
                'is_default': True
            },
            'en': {
                'name': 'English',
                'english_name': 'English',
                'code': 'en',
                'direction': 'ltr',
                'is_active': True,
                'is_default': False
            },
            'ja': {
                'name': '日本語',
                'english_name': 'Japanese',
                'code': 'ja',
                'direction': 'ltr',
                'is_active': True,
                'is_default': False
            },
            'zh': {
                'name': '中文',
                'english_name': 'Chinese',
                'code': 'zh',
                'direction': 'ltr',
                'is_active': True,
                'is_default': False
            }
        }
    
    def get_language(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin ngôn ngữ\"\"\"
        return self._languages.get(code)
    
    def get_all_languages(self) -> List[Dict]:
        \"\"\"Lấy tất cả ngôn ngữ\"\"\"
        return list(self._languages.values())
    
    def get_active_languages(self) -> List[Dict]:
        \"\"\"Lấy ngôn ngữ đang hoạt động\"\"\"
        return [l for l in self._languages.values() if l.get('is_active', True)]
    
    def get_default_language(self) -> Optional[Dict]:
        \"\"\"Lấy ngôn ngữ mặc định\"\"\"
        for lang in self._languages.values():
            if lang.get('is_default', False):
                return lang
        return None
    
    def add_language(self, code: str, name: str, english_name: str) -> bool:
        \"\"\"Thêm ngôn ngữ\"\"\"
        if code in self._languages:
            return False
        
        self._languages[code] = {
            'name': name,
            'english_name': english_name,
            'code': code,
            'direction': 'ltr',
            'is_active': True,
            'is_default': False
        }
        
        self.logger.info(f"Language added: {code}")
        return True
    
    def remove_language(self, code: str) -> bool:
        \"\"\"Xóa ngôn ngữ\"\"\"
        if code in self._languages and not self._languages[code].get('is_default', False):
            del self._languages[code]
            self.logger.info(f"Language removed: {code}")
            return True
        return False
    
    def set_default_language(self, code: str) -> bool:
        \"\"\"Set ngôn ngữ mặc định\"\"\"
        if code not in self._languages:
            return False
        
        for lang in self._languages.values():
            lang['is_default'] = False
        
        self._languages[code]['is_default'] = True
        self.logger.info(f"Default language set to: {code}")
        return True
