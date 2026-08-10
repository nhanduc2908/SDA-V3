\"\"\"
PASSWORD MANAGER - Quan ly mat khau
\"\"\"

import re
import random
import string
import logging
from typing import Optional, Dict, List


class PasswordManager:
    \"\"\"Quản lý mật khẩu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._password_history = {}
        self._failed_attempts = {}
        
        # Policy defaults
        self._min_length = 8
        self._require_uppercase = True
        self._require_lowercase = True
        self._require_numbers = True
        self._require_special = True
        self._max_attempts = 5
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("PasswordManager initialized")
        return True
    
    def validate(self, password: str) -> Dict[str, any]:
        \"\"\"Kiểm tra mật khẩu\"\"\"
        errors = []
        
        # Kiểm tra độ dài
        if len(password) < self._min_length:
            errors.append(f"Password must be at least {self._min_length} characters")
        
        # Kiểm tra chữ hoa
        if self._require_uppercase and not re.search(r'[A-Z]', password):
            errors.append("Password must contain at least one uppercase letter")
        
        # Kiểm tra chữ thường
        if self._require_lowercase and not re.search(r'[a-z]', password):
            errors.append("Password must contain at least one lowercase letter")
        
        # Kiểm tra số
        if self._require_numbers and not re.search(r'[0-9]', password):
            errors.append("Password must contain at least one number")
        
        # Kiểm tra ký tự đặc biệt
        if self._require_special and not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            errors.append("Password must contain at least one special character")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors
        }
    
    def generate(self, length: int = 12, include_special: bool = True) -> str:
        \"\"\"Tạo mật khẩu ngẫu nhiên\"\"\"
        chars = string.ascii_letters + string.digits
        if include_special:
            chars += "!@#$%^&*()"
        
        password = ''.join(random.choice(chars) for _ in range(length))
        
        # Đảm bảo có đủ các loại ký tự
        if not re.search(r'[A-Z]', password):
            password = password[:-1] + random.choice(string.ascii_uppercase)
        if not re.search(r'[a-z]', password):
            password = password[:-1] + random.choice(string.ascii_lowercase)
        if not re.search(r'[0-9]', password):
            password = password[:-1] + random.choice(string.digits)
        if include_special and not re.search(r'[!@#$%^&*()]', password):
            password = password[:-1] + random.choice("!@#$%^&*()")
        
        return ''.join(random.sample(password, len(password)))
    
    def record_failed_attempt(self, username: str) -> Dict[str, any]:
        \"\"\"Ghi nhận lần đăng nhập thất bại\"\"\"
        if username not in self._failed_attempts:
            self._failed_attempts[username] = 0
        
        self._failed_attempts[username] += 1
        attempts = self._failed_attempts[username]
        
        return {
            'attempts': attempts,
            'max_attempts': self._max_attempts,
            'locked': attempts >= self._max_attempts
        }
    
    def reset_failed_attempts(self, username: str):
        \"\"\"Reset số lần thất bại\"\"\"
        if username in self._failed_attempts:
            self._failed_attempts[username] = 0
    
    def is_locked(self, username: str) -> bool:
        \"\"\"Kiểm tra tài khoản bị khóa\"\"\"
        attempts = self._failed_attempts.get(username, 0)
        return attempts >= self._max_attempts
    
    def check_common_password(self, password: str) -> bool:
        \"\"\"Kiểm tra mật khẩu có phải là mật khẩu phổ biến\"\"\"
        common_passwords = [
            "password", "123456", "admin", "qwerty", "welcome",
            "password123", "letmein", "iloveyou", "abc123", "monkey"
        ]
        return password.lower() in common_passwords
    
    def check_password_history(self, username: str, password: str) -> bool:
        \"\"\"Kiểm tra lịch sử mật khẩu\"\"\"
        history = self._password_history.get(username, [])
        return password in history
    
    def add_to_history(self, username: str, password: str):
        \"\"\"Thêm vào lịch sử mật khẩu\"\"\"
        if username not in self._password_history:
            self._password_history[username] = []
        
        history = self._password_history[username]
        history.append(password)
        
        # Giữ tối đa 10 mật khẩu cũ
        if len(history) > 10:
            history.pop(0)
