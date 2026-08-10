\"\"\"
I18N MANAGER - Quan ly i18n
\"\"\"

from typing import Dict, Any, Optional
import logging


class I18nManager:
    \"\"\"Quản lý i18n\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._translations = {}
        self._current_language = "vi"
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("I18nManager initialized")
        return True
    
    def set_language(self, language: str) -> bool:
        \"\"\"Set ngôn ngữ\"\"\"
        if language in self._translations:
            self._current_language = language
            self.logger.info(f"Language set to: {language}")
            return True
        return False
    
    def get_language(self) -> str:
        \"\"\"Lấy ngôn ngữ hiện tại\"\"\"
        return self._current_language
    
    def t(self, key: str, **kwargs) -> str:
        \"\"\"Dịch chuỗi\"\"\"
        translations = self._translations.get(self._current_language, {})
        text = translations.get(key, key)
        
        # Thay thế các placeholder
        for k, v in kwargs.items():
            text = text.replace(f"{{{{{k}}}}}", str(v))
        
        return text
    
    def load_translations(self, language: str, translations: Dict[str, str]) -> bool:
        \"\"\"Load bản dịch\"\"\"
        self._translations[language] = translations
        self.logger.info(f"Loaded {len(translations)} translations for {language}")
        return True
    
    def get_supported_languages(self) -> list:
        \"\"\"Lấy danh sách ngôn ngữ hỗ trợ\"\"\"
        return list(self._translations.keys())
    
    def add_translation(self, language: str, key: str, value: str) -> bool:
        \"\"\"Thêm bản dịch\"\"\"
        if language not in self._translations:
            self._translations[language] = {}
        
        self._translations[language][key] = value
        self.logger.info(f"Added translation: {key} -> {value} ({language})")
        return True
