\"\"\"
AUDIT TRAIL - Dau vet kiem tra
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime
import logging


class AuditTrail:
    \"\"\"Quản lý dấu vết kiểm tra\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._trails = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("AuditTrail initialized")
        return True
    
    def add_entry(self, entity_id: str, action: str, user: str, 
                  old_data: Dict = None, new_data: Dict = None) -> Dict:
        \"\"\"Thêm dấu vết\"\"\"
        entry = {
            'timestamp': datetime.now().isoformat(),
            'entity_id': entity_id,
            'action': action,
            'user': user,
            'old_data': old_data,
            'new_data': new_data,
            'changes': self._compute_changes(old_data, new_data)
        }
        
        if entity_id not in self._trails:
            self._trails[entity_id] = []
        
        self._trails[entity_id].append(entry)
        self.logger.info(f"Audit trail: {entity_id} - {action} by {user}")
        return entry
    
    def _compute_changes(self, old_data: Dict, new_data: Dict) -> List[Dict]:
        \"\"\"Tính toán thay đổi\"\"\"
        changes = []
        if old_data and new_data:
            for key in set(old_data.keys()) | set(new_data.keys()):
                old_val = old_data.get(key)
                new_val = new_data.get(key)
                if old_val != new_val:
                    changes.append({
                        'field': key,
                        'old_value': old_val,
                        'new_value': new_val
                    })
        return changes
    
    def get_trail(self, entity_id: str) -> List[Dict]:
        \"\"\"Lấy dấu vết\"\"\"
        return self._trails.get(entity_id, [])
    
    def get_all_trails(self) -> Dict[str, List[Dict]]:
        \"\"\"Lấy tất cả dấu vết\"\"\"
        return self._trails
    
    def get_by_user(self, username: str) -> List[Dict]:
        \"\"\"Lấy dấu vết theo user\"\"\"
        results = []
        for trails in self._trails.values():
            for entry in trails:
                if entry.get('user') == username:
                    results.append(entry)
        return results
    
    def get_by_action(self, action: str) -> List[Dict]:
        \"\"\"Lấy dấu vết theo action\"\"\"
        results = []
        for trails in self._trails.values():
            for entry in trails:
                if entry.get('action') == action:
                    results.append(entry)
        return results
    
    def get_by_date_range(self, from_date: str, to_date: str) -> List[Dict]:
        \"\"\"Lấy dấu vết theo khoảng thời gian\"\"\"
        results = []
        from_dt = datetime.fromisoformat(from_date)
        to_dt = datetime.fromisoformat(to_date)
        
        for trails in self._trails.values():
            for entry in trails:
                entry_dt = datetime.fromisoformat(entry['timestamp'])
                if from_dt <= entry_dt <= to_dt:
                    results.append(entry)
        return results
    
    def clear(self, entity_id: str = None):
        \"\"\"Xóa dấu vết\"\"\"
        if entity_id:
            if entity_id in self._trails:
                del self._trails[entity_id]
        else:
            self._trails.clear()
        
        self.logger.info(f"Audit trail cleared for: {entity_id or 'all'}")
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_entries = sum(len(trails) for trails in self._trails.values())
        total_entities = len(self._trails)
        
        # Thống kê theo action
        action_counts = {}
        for trails in self._trails.values():
            for entry in trails:
                action = entry.get('action', 'unknown')
                action_counts[action] = action_counts.get(action, 0) + 1
        
        return {
            'total_entries': total_entries,
            'total_entities': total_entities,
            'by_action': action_counts
        }
