\"\"\"
FILE SHARING - Chia se file
\"\"\"

from typing import Dict, Any, Optional, List
import logging
import uuid
from datetime import datetime, timedelta


class FileSharing:
    \"\"\"Chia sẻ file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._shares = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileSharing initialized")
        return True
    
    def create_share(self, file_id: str, data: Dict) -> Dict:
        \"\"\"Tạo chia sẻ\"\"\"
        share_id = str(uuid.uuid4())[:8]
        
        share = {
            'id': share_id,
            'file_id': file_id,
            'share_token': str(uuid.uuid4()).replace('-', '')[:16],
            'shared_by': data.get('shared_by', 'system'),
            'shared_at': datetime.now().isoformat(),
            'expires_at': (datetime.now() + timedelta(days=data.get('expiry_days', 7))).isoformat(),
            'permissions': data.get('permissions', ['read']),
            'recipients': data.get('recipients', []),
            'is_active': True
        }
        
        self._shares[share_id] = share
        self.logger.info(f"Share created: {share_id}")
        return share
    
    def get_share(self, share_id: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin chia sẻ\"\"\"
        share = self._shares.get(share_id)
        
        if not share or not share.get('is_active'):
            return None
        
        # Kiểm tra hết hạn
        if datetime.fromisoformat(share['expires_at']) < datetime.now():
            share['is_active'] = False
            return None
        
        return share
    
    def get_share_by_token(self, token: str) -> Optional[Dict]:
        \"\"\"Lấy chia sẻ theo token\"\"\"
        for share in self._shares.values():
            if share['share_token'] == token and share.get('is_active'):
                return share
        return None
    
    def revoke_share(self, share_id: str) -> bool:
        \"\"\"Thu hồi chia sẻ\"\"\"
        if share_id in self._shares:
            self._shares[share_id]['is_active'] = False
            self.logger.info(f"Share revoked: {share_id}")
            return True
        return False
    
    def get_active_shares(self, file_id: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách chia sẻ đang hoạt động\"\"\"
        shares = [s for s in self._shares.values() if s.get('is_active')]
        
        if file_id:
            shares = [s for s in shares if s['file_id'] == file_id]
        
        return shares
