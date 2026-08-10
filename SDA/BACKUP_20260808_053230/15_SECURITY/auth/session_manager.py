\"\"\"
SESSION MANAGER - Quan ly session
\"\"\"

from typing import Optional, Dict
from datetime import datetime, timedelta
import uuid
import logging


class SessionManager:
    \"\"\"Quản lý session\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._sessions = {}
        self._session_timeout = 3600  # 1 hour
    
    def create_session(self, user_id: str, data: Dict = None) -> str:
        \"\"\"Tạo session\"\"\"
        session_id = str(uuid.uuid4())
        
        self._sessions[session_id] = {
            'user_id': user_id,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(seconds=self._session_timeout),
            'data': data or {},
            'active': True
        }
        
        self.logger.info(f"Session created: {session_id} for user {user_id}")
        return session_id
    
    def get_session(self, session_id: str) -> Optional[Dict]:
        \"\"\"Lấy session\"\"\"
        session = self._sessions.get(session_id)
        
        if not session or not session['active']:
            return None
        
        # Kiểm tra hết hạn
        if datetime.now() > session['expires_at']:
            self.delete_session(session_id)
            return None
        
        return session
    
    def update_session(self, session_id: str, data: Dict) -> bool:
        \"\"\"Cập nhật session\"\"\"
        session = self.get_session(session_id)
        if not session:
            return False
        
        session['data'].update(data)
        session['expires_at'] = datetime.now() + timedelta(seconds=self._session_timeout)
        return True
    
    def delete_session(self, session_id: str) -> bool:
        \"\"\"Xóa session\"\"\"
        if session_id in self._sessions:
            self._sessions[session_id]['active'] = False
            del self._sessions[session_id]
            self.logger.info(f"Session deleted: {session_id}")
            return True
        return False
    
    def get_user_sessions(self, user_id: str) -> List[str]:
        \"\"\"Lấy danh sách session của user\"\"\"
        return [
            sid for sid, session in self._sessions.items()
            if session['user_id'] == user_id and session['active']
        ]
    
    def cleanup_expired(self):
        \"\"\"Dọn dẹp session hết hạn\"\"\"
        expired = []
        for sid, session in self._sessions.items():
            if datetime.now() > session['expires_at']:
                expired.append(sid)
        
        for sid in expired:
            self.delete_session(sid)
        
        if expired:
            self.logger.info(f"Cleaned up {len(expired)} expired sessions")
