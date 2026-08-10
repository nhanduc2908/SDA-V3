\"\"\"
MFA MANAGER - Quan ly Multi-Factor Authentication
\"\"\"

import pyotp
import qrcode
import base64
from io import BytesIO
import logging
from typing import Optional, Dict
import time


class MFAManager:
    \"\"\"Quản lý MFA\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._users = {}
        self._totp_window = 30
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("MFAManager initialized")
        return True
    
    def generate_secret(self, user_id: str) -> Dict[str, str]:
        \"\"\"Tạo secret MFA\"\"\"
        secret = pyotp.random_base32()
        
        # Lưu secret
        self._users[user_id] = {
            'secret': secret,
            'enabled': False,
            'created_at': time.time()
        }
        
        return {
            'secret': secret,
            'provisioning_uri': self._get_provisioning_uri(user_id, secret),
            'qr_code': self._generate_qr_code(user_id, secret)
        }
    
    def _get_provisioning_uri(self, user_id: str, secret: str) -> str:
        \"\"\"Tạo URI provisioning\"\"\"
        return pyotp.totp.TOTP(secret).provisioning_uri(
            name=user_id,
            issuer_name="SDA System"
        )
    
    def _generate_qr_code(self, user_id: str, secret: str) -> str:
        \"\"\"Tạo QR code\"\"\"
        uri = self._get_provisioning_uri(user_id, secret)
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(uri)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Chuyển sang base64
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode()
    
    def enable_mfa(self, user_id: str) -> bool:
        \"\"\"Kích hoạt MFA\"\"\"
        if user_id in self._users:
            self._users[user_id]['enabled'] = True
            self.logger.info(f"MFA enabled for user: {user_id}")
            return True
        return False
    
    def disable_mfa(self, user_id: str) -> bool:
        \"\"\"Tắt MFA\"\"\"
        if user_id in self._users:
            self._users[user_id]['enabled'] = False
            self.logger.info(f"MFA disabled for user: {user_id}")
            return True
        return False
    
    def verify(self, user_id: str, token: str) -> bool:
        \"\"\"Xác minh MFA token\"\"\"
        if user_id not in self._users:
            return False
        
        user = self._users[user_id]
        if not user['enabled']:
            return False
        
        totp = pyotp.TOTP(user['secret'])
        return totp.verify(token)
    
    def get_status(self, user_id: str) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái MFA\"\"\"
        if user_id in self._users:
            user = self._users[user_id]
            return {
                'enabled': user['enabled'],
                'created_at': user['created_at']
            }
        return {'enabled': False}
