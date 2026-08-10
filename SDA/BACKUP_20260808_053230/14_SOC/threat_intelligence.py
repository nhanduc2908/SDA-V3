\"\"\"
THREAT INTELLIGENCE - Thong tin tinh bao
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime
import json
import logging


class ThreatIntelligence:
    \"\"\"Quản lý thông tin tình báo\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.threat_feeds = []
        self.iocs = []  # Indicators of Compromise
        self.intelligence_reports = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_feeds()
        self._load_iocs()
        self._initialized = True
        self.logger.info("ThreatIntelligence initialized")
        return True
    
    def _load_feeds(self):
        \"\"\"Tải nguồn thông tin\"\"\"
        self.threat_feeds = [
            {
                'id': 'feed-001',
                'name': 'Malware Domains',
                'source': 'https://malware-domains.com',
                'type': 'malware',
                'last_update': None
            },
            {
                'id': 'feed-002',
                'name': 'Phishing URLs',
                'source': 'https://phishing-urls.com',
                'type': 'phishing',
                'last_update': None
            },
            {
                'id': 'feed-003',
                'name': 'CVE Database',
                'source': 'https://cve.mitre.org',
                'type': 'vulnerability',
                'last_update': None
            }
        ]
    
    def _load_iocs(self):
        \"\"\"Tải Indicators of Compromise\"\"\"
        self.iocs = [
            {
                'id': 'ioc-001',
                'type': 'ip',
                'value': '192.168.1.100',
                'severity': 'high',
                'category': 'malware_c2',
                'description': 'Command & Control server',
                'added_at': datetime.now().isoformat()
            },
            {
                'id': 'ioc-002',
                'type': 'domain',
                'value': 'malware-example.com',
                'severity': 'critical',
                'category': 'malware_domain',
                'description': 'Known malware distribution domain',
                'added_at': datetime.now().isoformat()
            },
            {
                'id': 'ioc-003',
                'type': 'hash',
                'value': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
                'severity': 'critical',
                'category': 'malware_hash',
                'description': 'Known malware hash',
                'added_at': datetime.now().isoformat()
            }
        ]
    
    def get_iocs(self, severity: Optional[str] = None) -> List[Dict]:
        \"\"\"Lấy IOCS\"\"\"
        if severity:
            return [i for i in self.iocs if i.get('severity') == severity]
        return self.iocs
    
    def add_ioc(self, ioc: Dict) -> Dict:
        \"\"\"Thêm IOC\"\"\"
        ioc['id'] = f"ioc-{len(self.iocs) + 1:03d}"
        ioc['added_at'] = datetime.now().isoformat()
        self.iocs.append(ioc)
        self.logger.info(f"IOC added: {ioc['id']} - {ioc['value']}")
        return ioc
    
    def check_ioc(self, value: str) -> Optional[Dict]:
        \"\"\"Kiểm tra IOC\"\"\"
        for ioc in self.iocs:
            if ioc['value'].lower() == value.lower():
                return ioc
        return None
    
    def get_intelligence_report(self, threat_type: str = None) -> Dict:
        \"\"\"Lấy báo cáo tình báo\"\"\"
        return {
            'timestamp': datetime.now().isoformat(),
            'total_iocs': len(self.iocs),
            'iocs_by_category': self._count_by_field('category', self.iocs),
            'iocs_by_severity': self._count_by_field('severity', self.iocs),
            'active_threat_feeds': len(self.threat_feeds)
        }
    
    def _count_by_field(self, field: str, items: List[Dict]) -> Dict[str, int]:
        \"\"\"Đếm theo trường\"\"\"
        counts = {}
        for item in items:
            value = item.get(field, 'unknown')
            counts[value] = counts.get(value, 0) + 1
        return counts
