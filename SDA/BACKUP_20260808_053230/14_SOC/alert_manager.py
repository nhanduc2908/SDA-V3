\"\"\"
ALERT MANAGER - Quan ly canh bao
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime
import logging


class AlertManager:
    \"\"\"Quản lý cảnh báo\"\"\"
    
    SEVERITY_LEVELS = {
        'critical': 1,
        'high': 2,
        'medium': 3,
        'low': 4,
        'info': 5
    }
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.alerts = []
        self.alert_channels = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("AlertManager initialized")
        return True
    
    def create_alert(self, data: Dict[str, Any]) -> Dict[str, Any]:
        \"\"\"Tạo cảnh báo\"\"\"
        alert = {
            'id': len(self.alerts) + 1,
            'title': data.get('title', 'Unknown Alert'),
            'severity': data.get('severity', 'medium'),
            'type': data.get('type', 'general'),
            'source': data.get('source', 'system'),
            'message': data.get('message', ''),
            'timestamp': datetime.now().isoformat(),
            'status': data.get('status', 'active'),
            'acknowledged': False,
            'acknowledged_by': None,
            'acknowledged_at': None,
            'resolved': False,
            'resolved_at': None
        }
        
        self.alerts.append(alert)
        self._send_notification(alert)
        self.logger.info(f"Alert created: {alert['id']} - {alert['title']}")
        return alert
    
    def acknowledge_alert(self, alert_id: int, user: str) -> Optional[Dict]:
        \"\"\"Xác nhận cảnh báo\"\"\"
        for alert in self.alerts:
            if alert['id'] == alert_id:
                alert['acknowledged'] = True
                alert['acknowledged_by'] = user
                alert['acknowledged_at'] = datetime.now().isoformat()
                self.logger.info(f"Alert acknowledged: {alert_id} by {user}")
                return alert
        return None
    
    def resolve_alert(self, alert_id: int) -> Optional[Dict]:
        \"\"\"Giải quyết cảnh báo\"\"\"
        for alert in self.alerts:
            if alert['id'] == alert_id:
                alert['resolved'] = True
                alert['resolved_at'] = datetime.now().isoformat()
                alert['status'] = 'resolved'
                self.logger.info(f"Alert resolved: {alert_id}")
                return alert
        return None
    
    def get_alerts(self, severity: Optional[str] = None) -> List[Dict]:
        \"\"\"Lấy danh sách cảnh báo\"\"\"
        if severity:
            return [a for a in self.alerts if a.get('severity') == severity]
        return self.alerts
    
    def get_active_alerts(self) -> List[Dict]:
        \"\"\"Lấy cảnh báo đang hoạt động\"\"\"
        return [a for a in self.alerts if a.get('status') == 'active']
    
    def _send_notification(self, alert: Dict):
        \"\"\"Gửi thông báo\"\"\"
        # Gửi qua các kênh: email, SMS, push notification, etc.
        severity = alert.get('severity', 'unknown')
        if severity in ['critical', 'high']:
            self.logger.warning(f"CRITICAL ALERT: {alert['title']} - {alert['message']}")
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        severity_counts = {}
        status_counts = {}
        
        for alert in self.alerts:
            severity = alert.get('severity', 'unknown')
            status = alert.get('status', 'unknown')
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
            status_counts[status] = status_counts.get(status, 0) + 1
        
        return {
            'total_alerts': len(self.alerts),
            'active_alerts': len(self.get_active_alerts()),
            'by_severity': severity_counts,
            'by_status': status_counts
        }
