\"\"\"
DOCUMENT AUDIT - Kiem tra tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class DocumentAudit:
    \"\"\"Kiểm tra tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._audit_logs = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DocumentAudit initialized")
        return True
    
    def log_action(self, document_id: str, action: str, user: str, details: Dict = None) -> bool:
        \"\"\"Ghi log hành động\"\"\"
        log = {
            'id': len(self._audit_logs) + 1,
            'document_id': document_id,
            'action': action,
            'user': user,
            'details': details or {},
            'timestamp': datetime.now().isoformat()
        }
        
        self._audit_logs.append(log)
        self.logger.info(f"Audit log: {document_id} -> {action} by {user}")
        return True
    
    def get_audit_logs(self, document_id: str = None) -> List[Dict]:
        \"\"\"Lấy audit logs\"\"\"
        if document_id:
            return [l for l in self._audit_logs if l['document_id'] == document_id]
        return self._audit_logs
    
    def get_audit_summary(self, document_id: str) -> Dict:
        \"\"\"Lấy tóm tắt audit\"\"\"
        logs = self.get_audit_logs(document_id)
        
        actions = {}
        for log in logs:
            action = log['action']
            actions[action] = actions.get(action, 0) + 1
        
        return {
            'total_actions': len(logs),
            'actions': actions,
            'last_action': logs[-1] if logs else None
        }
    
    def clear_logs(self) -> bool:
        \"\"\"Xóa logs\"\"\"
        self._audit_logs = []
        self.logger.info("Audit logs cleared")
        return True
