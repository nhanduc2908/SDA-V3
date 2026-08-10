\"\"\"
AUDIT LOGGER - Ghi log kiem tra
\"\"\"

from typing import Dict, Any, Optional
import logging
import json
from datetime import datetime


class AuditLogger:
    \"\"\"Ghi log kiểm tra\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._log_file = "audit_logs.json"
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("AuditLogger initialized")
        return True
    
    def log(self, event_type: str, username: str, action: str, 
            status: str = "success", data: Dict = None, message: str = None) -> bool:
        \"\"\"Ghi log\"\"\"
        try:
            log_entry = {
                'timestamp': datetime.now().isoformat(),
                'event_type': event_type,
                'username': username,
                'action': action,
                'status': status,
                'data': data or {},
                'message': message
            }
            
            # Ghi vào file
            with open(self._log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
            
            self.logger.info(f"Audit log: {event_type} - {username} - {action}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to write audit log: {e}")
            return False
    
    def log_login(self, username: str, status: str, ip: str = None) -> bool:
        \"\"\"Ghi log đăng nhập\"\"\"
        return self.log(
            event_type='login',
            username=username,
            action='login',
            status=status,
            data={'ip': ip},
            message=f"User {username} {status} login"
        )
    
    def log_logout(self, username: str) -> bool:
        \"\"\"Ghi log đăng xuất\"\"\"
        return self.log(
            event_type='logout',
            username=username,
            action='logout',
            status='success',
            message=f"User {username} logged out"
        )
    
    def log_action(self, username: str, action: str, resource: str, 
                   status: str = "success", data: Dict = None) -> bool:
        \"\"\"Ghi log hành động\"\"\"
        return self.log(
            event_type='action',
            username=username,
            action=action,
            status=status,
            data={'resource': resource, **data} if data else {'resource': resource},
            message=f"User {username} {action} {resource}"
        )
    
    def log_error(self, username: str, error: str, context: Dict = None) -> bool:
        \"\"\"Ghi log lỗi\"\"\"
        return self.log(
            event_type='error',
            username=username,
            action='error',
            status='failure',
            data={'error': error, 'context': context or {}},
            message=f"Error for user {username}: {error}"
        )
    
    def log_security_event(self, event_type: str, username: str, 
                           severity: str, message: str) -> bool:
        \"\"\"Ghi log sự kiện bảo mật\"\"\"
        return self.log(
            event_type=event_type,
            username=username,
            action='security',
            status='warning',
            data={'severity': severity},
            message=message
        )
