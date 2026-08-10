\"\"\"
INCIDENT MANAGER - Quan ly su co
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime
import logging
import uuid


class IncidentManager:
    \"\"\"Quản lý sự cố bảo mật\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.incidents = []
        self.incident_types = {
            'security_breach': 'Vi phạm bảo mật',
            'malware_infection': 'Nhiễm mã độc',
            'unauthorized_access': 'Truy cập trái phép',
            'data_leak': 'Rò rỉ dữ liệu',
            'dos_attack': 'Tấn công DoS',
            'policy_violation': 'Vi phạm chính sách'
        }
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("IncidentManager initialized")
        return True
    
    def create_incident(self, data: Dict[str, Any]) -> Dict[str, Any]:
        \"\"\"Tạo sự cố mới\"\"\"
        incident = {
            'id': str(uuid.uuid4())[:8],
            'title': data.get('title', 'Unknown Incident'),
            'type': data.get('type', 'security_breach'),
            'severity': data.get('severity', 'medium'),
            'status': data.get('status', 'open'),
            'description': data.get('description', ''),
            'source': data.get('source', 'unknown'),
            'detected_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
            'assigned_to': data.get('assigned_to'),
            'resolution': data.get('resolution'),
            'notes': data.get('notes', [])
        }
        
        self.incidents.append(incident)
        self.logger.info(f"Incident created: {incident['id']} - {incident['title']}")
        return incident
    
    def update_incident(self, incident_id: str, data: Dict[str, Any]) -> Optional[Dict]:
        \"\"\"Cập nhật sự cố\"\"\"
        for incident in self.incidents:
            if incident['id'] == incident_id:
                incident.update(data)
                incident['updated_at'] = datetime.now().isoformat()
                self.logger.info(f"Incident updated: {incident_id}")
                return incident
        return None
    
    def close_incident(self, incident_id: str, resolution: str) -> Optional[Dict]:
        \"\"\"Đóng sự cố\"\"\"
        return self.update_incident(incident_id, {
            'status': 'closed',
            'resolution': resolution,
            'closed_at': datetime.now().isoformat()
        })
    
    def get_incident(self, incident_id: str) -> Optional[Dict]:
        \"\"\"Lấy sự cố theo ID\"\"\"
        for incident in self.incidents:
            if incident['id'] == incident_id:
                return incident
        return None
    
    def get_incidents(self, status: Optional[str] = None) -> List[Dict]:
        \"\"\"Lấy danh sách sự cố\"\"\"
        if status:
            return [i for i in self.incidents if i.get('status') == status]
        return self.incidents
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        status_counts = {}
        severity_counts = {}
        type_counts = {}
        
        for incident in self.incidents:
            status = incident.get('status', 'unknown')
            severity = incident.get('severity', 'unknown')
            type_ = incident.get('type', 'unknown')
            
            status_counts[status] = status_counts.get(status, 0) + 1
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
            type_counts[type_] = type_counts.get(type_, 0) + 1
        
        return {
            'total_incidents': len(self.incidents),
            'by_status': status_counts,
            'by_severity': severity_counts,
            'by_type': type_counts
        }
