\"\"\"
KEY MANAGER - Quan ly khoa
\"\"\"

import os
import json
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
import logging
from typing import Optional, Dict


class KeyManager:
    \"\"\"Quản lý khóa mã hóa\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._keys = {}
        self._key_dir = "keys"
        self._master_key = None
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        if not os.path.exists(self._key_dir):
            os.makedirs(self._key_dir)
        
        self._load_master_key()
        self._initialized = True
        self.logger.info("KeyManager initialized")
        return True
    
    def _load_master_key(self):
        \"\"\"Tải master key\"\"\"
        master_key_file = f"{self._key_dir}/master.key"
        
        if os.path.exists(master_key_file):
            with open(master_key_file, 'rb') as f:
                self._master_key = f.read()
        else:
            self._master_key = Fernet.generate_key()
            with open(master_key_file, 'wb') as f:
                f.write(self._master_key)
    
    def generate_key(self, key_id: str, key_type: str = "symmetric") -> Dict:
        \"\"\"Tạo khóa\"\"\"
        if key_type == "symmetric":
            key = Fernet.generate_key()
            self._keys[key_id] = {
                'type': 'symmetric',
                'key': base64.b64encode(key).decode(),
                'created_at': time.time()
            }
        elif key_type == "asymmetric":
            private_key = rsa.generate_private_key(
                public_exponent=65537,
                key_size=2048
            )
            public_key = private_key.public_key()
            
            self._keys[key_id] = {
                'type': 'asymmetric',
                'private_key': base64.b64encode(
                    private_key.private_bytes(
                        encoding=serialization.Encoding.PEM,
                        format=serialization.PrivateFormat.PKCS8,
                        encryption_algorithm=serialization.NoEncryption()
                    )
                ).decode(),
                'public_key': base64.b64encode(
                    public_key.public_bytes(
                        encoding=serialization.Encoding.PEM,
                        format=serialization.PublicFormat.SubjectPublicKeyInfo
                    )
                ).decode(),
                'created_at': time.time()
            }
        else:
            raise ValueError(f"Unsupported key type: {key_type}")
        
        return self._keys[key_id]
    
    def get_key(self, key_id: str) -> Optional[Dict]:
        \"\"\"Lấy khóa\"\"\"
        return self._keys.get(key_id)
    
    def get_keys(self) -> Dict:
        \"\"\"Lấy tất cả khóa\"\"\"
        return self._keys
    
    def delete_key(self, key_id: str) -> bool:
        \"\"\"Xóa khóa\"\"\"
        if key_id in self._keys:
            del self._keys[key_id]
            return True
        return False
    
    def encrypt_with_key(self, key_id: str, data: str) -> Optional[str]:
        \"\"\"Mã hóa với khóa\"\"\"
        key_data = self.get_key(key_id)
        if not key_data:
            return None
        
        if key_data['type'] == 'symmetric':
            key = base64.b64decode(key_data['key'])
            cipher = Fernet(key)
            encrypted = cipher.encrypt(data.encode())
            return base64.b64encode(encrypted).decode()
        else:
            # Asymmetric encryption
            public_key = serialization.load_pem_public_key(
                base64.b64decode(key_data['public_key'])
            )
            encrypted = public_key.encrypt(
                data.encode(),
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            return base64.b64encode(encrypted).decode()
    
    def decrypt_with_key(self, key_id: str, encrypted_data: str) -> Optional[str]:
        \"\"\"Giải mã với khóa\"\"\"
        key_data = self.get_key(key_id)
        if not key_data:
            return None
        
        try:
            if key_data['type'] == 'symmetric':
                key = base64.b64decode(key_data['key'])
                cipher = Fernet(key)
                decrypted = cipher.decrypt(base64.b64decode(encrypted_data))
                return decrypted.decode()
            else:
                # Asymmetric decryption
                private_key = serialization.load_pem_private_key(
                    base64.b64decode(key_data['private_key']),
                    password=None
                )
                decrypted = private_key.decrypt(
                    base64.b64decode(encrypted_data),
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                return decrypted.decode()
        except Exception as e:
            self.logger.error(f"Decryption failed: {e}")
            return None
