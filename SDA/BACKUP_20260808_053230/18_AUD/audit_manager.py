\"\"\"
AUDIT MANAGER - Quan ly Audit chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class AuditManager(metaclass=Singleton):
    \"\"\"Quản lý Audit tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._audit_logs = []
        self._events = []
        self._rules = []
        self._findings = []
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Audit Manager\"\"\"
        try:
            from .audit_logger import AuditLogger
            from .audit_trail import AuditTrail
            from .behavior_analyzer import BehaviorAnalyzer
            from .anomaly_detector import AnomalyDetector
            from .compliance_checker import ComplianceChecker
            
            self.audit_logger = AuditLogger()
            self.audit_trail = AuditTrail()
            self.behavior_analyzer = BehaviorAnalyzer()
            self.anomaly_detector = AnomalyDetector()
            self.compliance_checker = ComplianceChecker()
            
            self.audit_logger.initialize()
            self.audit_trail.initialize()
            self.behavior_analyzer.initialize()
            self.anomaly_detector.initialize()
            self.compliance_checker.initialize()
            
            self._load_default_rules()
            self._initialized = True
            self.logger.info("Audit Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Audit Manager: {e}")
            return False
    
    def _load_default_rules(self):
        \"\"\"Tải rules mặc định\"\"\"
        default_rules = [
            {
                'name': 'failed_login_detection',
                'description': 'Phát hiện đăng nhập thất bại nhiều lần',
                'severity': 'high',
                'condition_type': 'event',
                'condition': {'event_type': 'login_failed', 'count': 5, 'time_window': 300},
                'actions': ['log', 'notify', 'alert'],
                'notify': True,
                'is_system': True
            },
            {
                'name': 'sensitive_data_access',
                'description': 'Theo dõi truy cập dữ liệu nhạy cảm',
                'severity': 'critical',
                'condition_type': 'resource',
                'condition': {'resource_type': 'sensitive_data', 'action': 'view'},
                'actions': ['log', 'notify'],
                'notify': True,
                'is_system': True
            },
            {
                'name': 'mass_export_detection',
                'description': 'Phát hiện xuất dữ liệu hàng loạt',
                'severity': 'high',
                'condition_type': 'event',
                'condition': {'event_type': 'export', 'count': 10, 'time_window': 60},
                'actions': ['log', 'notify', 'alert'],
                'notify': True,
                'is_system': True
            },
            {
                'name': 'privilege_escalation',
                'description': 'Theo dõi leo thang quyền',
                'severity': 'critical',
                'condition_type': 'event',
                'condition': {'event_type': 'role_change', 'action': 'assign_high_privilege'},
                'actions': ['log', 'notify', 'alert', 'block'],
                'notify': True,
                'is_system': True
            },
            {
                'name': 'unusual_activity_detection',
                'description': 'Phát hiện hoạt động bất thường',
                'severity': 'medium',
                'condition_type': 'behavior',
                'condition': {'deviation': 'high'},
                'actions': ['log', 'notify'],
                'notify': True,
                'is_system': True
            }
        ]
        
        from .models.audit_rule import AuditRule
        for rule_data in default_rules:
            rule = AuditRule(**rule_data)
            self._rules.append(rule)
    
    def log_event(self, event_data: Dict[str, Any]) -> bool:
        \"\"\"Ghi log sự kiện\"\"\"
        try:
            from .models.audit_log import AuditLog
            log = AuditLog(**event_data)
            self._audit_logs.append(log)
            
            # Kiểm tra rules
            self._check_rules(log)
            
            self.logger.info(f"Audit log created: {log.event_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to log event: {e}")
            return False
    
    def _check_rules(self, log: AuditLog):
        \"\"\"Kiểm tra rules\"\"\"
        for rule in self._rules:
            if not rule.is_active:
                continue
            
            if self._matches_rule(log, rule):
                self._execute_rule_actions(rule, log)
    
    def _matches_rule(self, log: AuditLog, rule: AuditRule) -> bool:
        \"\"\"Kiểm tra log có khớp rule không\"\"\"
        condition = rule.condition
        
        if rule.condition_type == 'event':
            if condition.get('event_type') == log.event_type:
                # Kiểm tra count trong time window
                count = self._count_events(log.event_type, condition.get('time_window', 300))
                if count >= condition.get('count', 1):
                    return True
        
        elif rule.condition_type == 'resource':
            if condition.get('resource_type') == log.resource_type:
                return True
        
        elif rule.condition_type == 'user':
            if condition.get('username') == log.username:
                return True
        
        return False
    
    def _count_events(self, event_type: str, time_window: int) -> int:
        \"\"\"Đếm số sự kiện trong khoảng thời gian\"\"\"
        now = datetime.now()
        count = 0
        for log in self._audit_logs:
            if log.event_type == event_type:
                time_diff = (now - log.timestamp).total_seconds()
                if time_diff <= time_window:
                    count += 1
        return count
    
    def _execute_rule_actions(self, rule: AuditRule, log: AuditLog):
        \"\"\"Thực thi actions của rule\"\"\"
        for action in rule.actions:
            if action == 'log':
                self.logger.info(f"Rule triggered: {rule.name} - {log.event_type}")
            elif action == 'notify':
                self._send_notification(rule, log)
            elif action == 'alert':
                self._create_alert(rule, log)
            elif action == 'block':
                self._block_action(log)
    
    def _send_notification(self, rule: AuditRule, log: AuditLog):
        \"\"\"Gửi thông báo\"\"\"
        message = f"Audit Rule Triggered: {rule.name}\nEvent: {log.event_type}\nUser: {log.username}"
        self.logger.warning(f"Notification: {message}")
    
    def _create_alert(self, rule: AuditRule, log: AuditLog):
        \"\"\"Tạo cảnh báo\"\"\"
        from ..models.audit_finding import AuditFinding
        finding = AuditFinding(
            title=f"Audit Rule: {rule.name}",
            description=f"Rule triggered by event: {log.event_type}",
            severity=rule.severity,
            rule_id=rule.id,
            event_id=log.event_id
        )
        self._findings.append(finding)
    
    def _block_action(self, log: AuditLog):
        \"\"\"Chặn hành động\"\"\"
        self.logger.warning(f"Action blocked: {log.action} by {log.username}")
    
    def get_logs(self, filters: Dict = None) -> List[Dict]:
        \"\"\"Lấy logs\"\"\"
        logs = self._audit_logs
        
        if filters:
            if filters.get('event_type'):
                logs = [l for l in logs if l.event_type == filters['event_type']]
            if filters.get('username'):
                logs = [l for l in logs if l.username == filters['username']]
            if filters.get('status'):
                logs = [l for l in logs if l.status == filters['status']]
            if filters.get('from_date'):
                from_date = datetime.fromisoformat(filters['from_date'])
                logs = [l for l in logs if l.timestamp >= from_date]
            if filters.get('to_date'):
                to_date = datetime.fromisoformat(filters['to_date'])
                logs = [l for l in logs if l.timestamp <= to_date]
        
        return [l.dict() for l in logs]
    
    def get_findings(self, severity: str = None) -> List[Dict]:
        \"\"\"Lấy findings\"\"\"
        findings = self._findings
        if severity:
            findings = [f for f in findings if f.severity == severity]
        return [f.dict() for f in findings]
    
    def get_rules(self) -> List[Dict]:
        \"\"\"Lấy rules\"\"\"
        return [r.dict() for r in self._rules]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_logs = len(self._audit_logs)
        total_findings = len(self._findings)
        
        # Thống kê theo loại sự kiện
        event_counts = {}
        for log in self._audit_logs:
            event_counts[log.event_type] = event_counts.get(log.event_type, 0) + 1
        
        # Thống kê theo severity
        severity_counts = {}
        for log in self._audit_logs:
            severity_counts[log.event_severity] = severity_counts.get(log.event_severity, 0) + 1
        
        return {
            'total_logs': total_logs,
            'total_findings': total_findings,
            'by_event_type': event_counts,
            'by_severity': severity_counts,
            'active_rules': len([r for r in self._rules if r.is_active])
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'audit_manager': self._initialized,
            'audit_logger': hasattr(self, 'audit_logger'),
            'audit_trail': hasattr(self, 'audit_trail'),
            'behavior_analyzer': hasattr(self, 'behavior_analyzer'),
            'anomaly_detector': hasattr(self, 'anomaly_detector'),
            'compliance_checker': hasattr(self, 'compliance_checker')
        }
