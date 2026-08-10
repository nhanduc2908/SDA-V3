\"\"\"
THREAT DETECTOR - Phat hien moi de doa
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime
import re
import logging


class ThreatDetector:
    \"\"\"Phát hiện mối đe dọa\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.threats = []
        self.threat_patterns = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_threat_patterns()
        self._initialized = True
        self.logger.info("ThreatDetector initialized")
        return True
    
    def _load_threat_patterns(self):
        \"\"\"Tải mẫu mối đe dọa\"\"\"
        self.threat_patterns = [
            {
                'id': 'THREAT-001',
                'name': 'SQL Injection',
                'pattern': r'(SELECT|INSERT|UPDATE|DELETE).*FROM.*WHERE',
                'severity': 'critical',
                'type': 'injection'
            },
            {
                'id': 'THREAT-002',
                'name': 'XSS Attack',
                'pattern': r'<script>.*</script>',
                'severity': 'high',
                'type': 'xss'
            },
            {
                'id': 'THREAT-003',
                'name': 'Brute Force',
                'pattern': r'login.*failed.*[0-9]{3,}',
                'severity': 'high',
                'type': 'bruteforce'
            },
            {
                'id': 'THREAT-004',
                'name': 'Malware Signature',
                'pattern': r'(malware|virus|trojan|ransomware)',
                'severity': 'critical',
                'type': 'malware'
            },
            {
                'id': 'THREAT-005',
                'name': 'Suspicious File',
                'pattern': r'\.(exe|bat|cmd|vbs|js)$',
                'severity': 'medium',
                'type': 'suspicious_file'
            },
            {
                'id': 'THREAT-006',
                'name': 'Port Scan',
                'pattern': r'port.*[0-9]{1,5}.*scan',
                'severity': 'medium',
                'type': 'portscan'
            }
        ]
    
    def scan(self, data: str) -> List[Dict[str, Any]]:
        \"\"\"Quét dữ liệu tìm mối đe dọa\"\"\"
        detected_threats = []
        
        for pattern in self.threat_patterns:
            if re.search(pattern['pattern'], data, re.IGNORECASE):
                threat = pattern.copy()
                threat['detected_at'] = datetime.now().isoformat()
                threat['data'] = data[:100]  # Lưu một phần dữ liệu
                detected_threats.append(threat)
                self.threats.append(threat)
                
                self.logger.warning(
                    f"Threat detected: {threat['name']} "
                    f"(Severity: {threat['severity']})"
                )
        
        return detected_threats
    
    def get_threats(self, severity: Optional[str] = None) -> List[Dict]:
        \"\"\"Lấy danh sách mối đe dọa\"\"\"
        if severity:
            return [t for t in self.threats if t.get('severity') == severity]
        return self.threats
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        severities = {}
        types = {}
        
        for threat in self.threats:
            severity = threat.get('severity', 'unknown')
            type_ = threat.get('type', 'unknown')
            severities[severity] = severities.get(severity, 0) + 1
            types[type_] = types.get(type_, 0) + 1
        
        return {
            'total_threats': len(self.threats),
            'by_severity': severities,
            'by_type': types
        }
