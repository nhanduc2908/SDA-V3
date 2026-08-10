\"\"\"
SOC MANAGER - Quan ly Security Operations Center
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime
import json
import logging
from ..utils.singleton import Singleton


class SOCManager(metaclass=Singleton):
    \"\"\"Quan ly SOC trung tam\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._status = "stopped"
        self._incidents = []
        self._alerts = []
        self._threats = []
        self._start_time = None
        
        # Các module con
        self.threat_detector = None
        self.incident_manager = None
        self.alert_manager = None
        self.threat_intelligence = None
        self.vulnerability_scanner = None
        
        self._setup_logging()
    
    def _setup_logging(self):
        \"\"\"Thiết lập logging\"\"\"
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo SOC\"\"\"
        try:
            # Khởi tạo các module
            from .threat_detector import ThreatDetector
            from .incident_manager import IncidentManager
            from .alert_manager import AlertManager
            from .threat_intelligence import ThreatIntelligence
            from .vulnerability_scanner import VulnerabilityScanner
            
            self.threat_detector = ThreatDetector()
            self.incident_manager = IncidentManager()
            self.alert_manager = AlertManager()
            self.threat_intelligence = ThreatIntelligence()
            self.vulnerability_scanner = VulnerabilityScanner()
            
            # Khởi tạo từng module
            self.threat_detector.initialize()
            self.incident_manager.initialize()
            self.alert_manager.initialize()
            self.threat_intelligence.initialize()
            self.vulnerability_scanner.initialize()
            
            self._initialized = True
            self._status = "running"
            self._start_time = datetime.now()
            
            self.logger.info("SOC initialized successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize SOC: {e}")
            self._status = "error"
            return False
    
    def start(self):
        \"\"\"Bắt đầu SOC\"\"\"
        if not self._initialized:
            self.initialize()
        self._status = "running"
        self.logger.info("SOC started")
    
    def stop(self):
        \"\"\"Dừng SOC\"\"\"
        self._status = "stopped"
        self.logger.info("SOC stopped")
    
    def get_status(self) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái SOC\"\"\"
        return {
            'status': self._status,
            'initialized': self._initialized,
            'start_time': self._start_time.isoformat() if self._start_time else None,
            'incidents_count': len(self._incidents),
            'alerts_count': len(self._alerts),
            'threats_count': len(self._threats),
            'uptime': str(datetime.now() - self._start_time) if self._start_time else None
        }
    
    def get_incidents(self, status: Optional[str] = None) -> List[Dict]:
        \"\"\"Lấy danh sách sự cố\"\"\"
        if status:
            return [i for i in self._incidents if i.get('status') == status]
        return self._incidents
    
    def get_alerts(self, severity: Optional[str] = None) -> List[Dict]:
        \"\"\"Lấy danh sách cảnh báo\"\"\"
        if severity:
            return [a for a in self._alerts if a.get('severity') == severity]
        return self._alerts
    
    def add_incident(self, incident: Dict) -> None:
        \"\"\"Thêm sự cố\"\"\"
        incident['id'] = len(self._incidents) + 1
        incident['timestamp'] = datetime.now().isoformat()
        self._incidents.append(incident)
        self.logger.info(f"New incident added: {incident.get('title')}")
    
    def add_alert(self, alert: Dict) -> None:
        \"\"\"Thêm cảnh báo\"\"\"
        alert['id'] = len(self._alerts) + 1
        alert['timestamp'] = datetime.now().isoformat()
        self._alerts.append(alert)
        self.logger.info(f"New alert added: {alert.get('title')}")
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_incidents': len(self._incidents),
            'total_alerts': len(self._alerts),
            'total_threats': len(self._threats),
            'incidents_by_severity': self._count_by_field('severity', self._incidents),
            'alerts_by_severity': self._count_by_field('severity', self._alerts),
            'incidents_by_status': self._count_by_field('status', self._incidents)
        }
    
    def _count_by_field(self, field: str, items: List[Dict]) -> Dict[str, int]:
        \"\"\"Đếm theo trường\"\"\"
        counts = {}
        for item in items:
            value = item.get(field, 'unknown')
            counts[value] = counts.get(value, 0) + 1
        return counts
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'soc_manager': self._initialized,
            'threat_detector': self.threat_detector is not None,
            'incident_manager': self.incident_manager is not None,
            'alert_manager': self.alert_manager is not None,
            'threat_intelligence': self.threat_intelligence is not None,
            'vulnerability_scanner': self.vulnerability_scanner is not None
        }
