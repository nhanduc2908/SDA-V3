\"\"\"
TRANSLATION MANAGER - Quan ly dich thuật chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class TranslationManager(metaclass=Singleton):
    \"\"\"Quản lý Translation tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._translations = {}
        self._languages = {}
        self._current_locale = "vi"
        self._default_locale = "vi"
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Translation Manager\"\"\"
        try:
            from .i18n_manager import I18nManager
            from .locale_manager import LocaleManager
            from .language_manager import LanguageManager
            from .translation_loader import TranslationLoader
            
            self.i18n_manager = I18nManager()
            self.locale_manager = LocaleManager()
            self.language_manager = LanguageManager()
            self.translation_loader = TranslationLoader()
            
            self.i18n_manager.initialize()
            self.locale_manager.initialize()
            self.language_manager.initialize()
            self.translation_loader.initialize()
            
            self._load_default_languages()
            self._load_default_translations()
            self._initialized = True
            self.logger.info("Translation Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Translation Manager: {e}")
            return False
    
    def _load_default_languages(self):
        \"\"\"Tải ngôn ngữ mặc định\"\"\"
        from .models.language import Language
        
        default_languages = [
            Language(code="vi", name="Vietnamese", native_name="Tiếng Việt", is_default=True),
            Language(code="en", name="English", native_name="English"),
            Language(code="ja", name="Japanese", native_name="日本語"),
            Language(code="zh", name="Chinese", native_name="中文")
        ]
        
        for lang in default_languages:
            self._languages[lang.code] = lang
    
    def _load_default_translations(self):
        \"\"\"Tải bản dịch mặc định\"\"\"
        from .models.translation import Translation
        
        default_translations = [
            # Vietnamese
            Translation(key="welcome", locale="vi", value="Chào mừng", domain="messages"),
            Translation(key="dashboard", locale="vi", value="Tổng quan", domain="ui"),
            Translation(key="settings", locale="vi", value="Cài đặt", domain="ui"),
            Translation(key="error.general", locale="vi", value="Đã có lỗi xảy ra", domain="errors"),
            Translation(key="success", locale="vi", value="Thành công", domain="messages"),
            Translation(key="cancel", locale="vi", value="Hủy", domain="ui"),
            Translation(key="save", locale="vi", value="Lưu", domain="ui"),
            Translation(key="delete", locale="vi", value="Xóa", domain="ui"),
            Translation(key="edit", locale="vi", value="Sửa", domain="ui"),
            Translation(key="search", locale="vi", value="Tìm kiếm", domain="ui"),
            
            # English
            Translation(key="welcome", locale="en", value="Welcome", domain="messages"),
            Translation(key="dashboard", locale="en", value="Dashboard", domain="ui"),
            Translation(key="settings", locale="en", value="Settings", domain="ui"),
            Translation(key="error.general", locale="en", value="An error occurred", domain="errors"),
            Translation(key="success", locale="en", value="Success", domain="messages"),
            Translation(key="cancel", locale="en", value="Cancel", domain="ui"),
            Translation(key="save", locale="en", value="Save", domain="ui"),
            Translation(key="delete", locale="en", value="Delete", domain="ui"),
            Translation(key="edit", locale="en", value="Edit", domain="ui"),
            Translation(key="search", locale="en", value="Search", domain="ui"),
            
            # Japanese
            Translation(key="welcome", locale="ja", value="ようこそ", domain="messages"),
            Translation(key="dashboard", locale="ja", value="ダッシュボード", domain="ui"),
            Translation(key="settings", locale="ja", value="設定", domain="ui"),
            Translation(key="error.general", locale="ja", value="エラーが発生しました", domain="errors"),
            Translation(key="success", locale="ja", value="成功", domain="messages"),
            
            # Chinese
            Translation(key="welcome", locale="zh", value="欢迎", domain="messages"),
            Translation(key="dashboard", locale="zh", value="仪表板", domain="ui"),
            Translation(key="settings", locale="zh", value="设置", domain="ui"),
            Translation(key="error.general", locale="zh", value="发生错误", domain="errors"),
            Translation(key="success", locale="zh", value="成功", domain="messages")
        ]
        
        for trans in default_translations:
            key = f"{trans.locale}:{trans.key}"
            self._translations[key] = trans
    
    def translate(self, key: str, locale: str = None, default: str = None) -> str:
        \"\"\"Dịch chuỗi\"\"\"
        if not locale:
            locale = self._current_locale
        
        search_key = f"{locale}:{key}"
        
        if search_key in self._translations:
            return self._translations[search_key].value
        
        # Thử fallback sang default locale
        if locale != self._default_locale:
            fallback_key = f"{self._default_locale}:{key}"
            if fallback_key in self._translations:
                return self._translations[fallback_key].value
        
        return default or key
    
    def get_translations(self, locale: str = None) -> Dict[str, str]:
        \"\"\"Lấy tất cả bản dịch của một locale\"\"\"
        if not locale:
            locale = self._current_locale
        
        result = {}
        for key, trans in self._translations.items():
            if trans.locale == locale:
                result[trans.key] = trans.value
        
        return result
    
    def set_locale(self, locale: str) -> bool:
        \"\"\"Set ngôn ngữ hiện tại\"\"\"
        if locale in self._languages:
            self._current_locale = locale
            self.logger.info(f"Locale changed to: {locale}")
            return True
        return False
    
    def get_locale(self) -> str:
        \"\"\"Lấy ngôn ngữ hiện tại\"\"\"
        return self._current_locale
    
    def get_languages(self) -> List[Dict]:
        \"\"\"Lấy danh sách ngôn ngữ\"\"\"
        return [l.dict() for l in self._languages.values()]
    
    def add_translation(self, key: str, locale: str, value: str, domain: str = "messages") -> bool:
        \"\"\"Thêm bản dịch\"\"\"
        from .models.translation import Translation
        
        trans_key = f"{locale}:{key}"
        if trans_key in self._translations:
            return False
        
        translation = Translation(
            key=key,
            locale=locale,
            value=value,
            domain=domain
        )
        
        self._translations[trans_key] = translation
        self.logger.info(f"Translation added: {key} ({locale})")
        return True
    
    def update_translation(self, key: str, locale: str, value: str) -> bool:
        \"\"\"Cập nhật bản dịch\"\"\"
        trans_key = f"{locale}:{key}"
        if trans_key not in self._translations:
            return False
        
        self._translations[trans_key].value = value
        self._translations[trans_key].updated_at = datetime.now()
        self.logger.info(f"Translation updated: {key} ({locale})")
        return True
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._translations)
        
        by_locale = {}
        for trans in self._translations.values():
            locale = trans.locale
            if locale not in by_locale:
                by_locale[locale] = 0
            by_locale[locale] += 1
        
        return {
            'total_translations': total,
            'by_locale': by_locale,
            'total_languages': len(self._languages),
            'current_locale': self._current_locale
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'translation_manager': self._initialized,
            'i18n_manager': hasattr(self, 'i18n_manager'),
            'locale_manager': hasattr(self, 'locale_manager'),
            'language_manager': hasattr(self, 'language_manager'),
            'translation_loader': hasattr(self, 'translation_loader')
        }
