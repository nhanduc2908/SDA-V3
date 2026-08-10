\"\"\"
PROFILE MANAGER - Quan ly ho so nguoi dung
\"\"\"

from typing import Dict, Optional
import logging


class ProfileManager:
    \"\"\"Quản lý hồ sơ người dùng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._profiles = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ProfileManager initialized")
        return True
    
    def get_profile(self, username: str) -> Dict:
        \"\"\"Lấy hồ sơ\"\"\"
        return self._profiles.get(username, {})
    
    def update_profile(self, username: str, data: Dict) -> bool:
        \"\"\"Cập nhật hồ sơ\"\"\"
        if username not in self._profiles:
            self._profiles[username] = {}
        
        self._profiles[username].update(data)
        self.logger.info(f"Profile updated for: {username}")
        return True
    
    def update_avatar(self, username: str, avatar_data: str) -> bool:
        \"\"\"Cập nhật avatar\"\"\"
        return self.update_profile(username, {'avatar': avatar_data})
    
    def update_preferences(self, username: str, preferences: Dict) -> bool:
        \"\"\"Cập nhật sở thích\"\"\"
        return self.update_profile(username, {'preferences': preferences})
    
    def get_preferences(self, username: str) -> Dict:
        \"\"\"Lấy sở thích\"\"\"
        profile = self.get_profile(username)
        return profile.get('preferences', {})
    
    def get_avatar(self, username: str) -> Optional[str]:
        \"\"\"Lấy avatar\"\"\"
        profile = self.get_profile(username)
        return profile.get('avatar')
