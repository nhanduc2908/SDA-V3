\"\"\"
ANOMALY DETECTOR - Phat hien bat thuong
\"\"\"

from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import logging
import statistics


class AnomalyDetector:
    \"\"\"Phát hiện bất thường\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._thresholds = {}
        self._history = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_thresholds()
        self._initialized = True
        self.logger.info("AnomalyDetector initialized")
        return True
    
    def _load_default_thresholds(self):
        \"\"\"Tải ngưỡng mặc định\"\"\"
        self._thresholds = {
            'login_attempts': {'max': 10, 'time_window': 300},
            'data_export': {'max': 5, 'time_window': 60},
            'failed_actions': {'max': 3, 'time_window': 300},
            'sensitive_access': {'max': 2, 'time_window': 60}
        }
    
    def detect_login_anomaly(self, username: str, ip: str = None) -> Dict:
        \"\"\"Phát hiện bất thường đăng nhập\"\"\"
        # Kiểm tra số lần đăng nhập thất bại
        failed_logins = self._count_events(username, 'login_failed', 300)
        
        if failed_logins >= self._thresholds['login_attempts']['max']:
            return {
                'type': 'login_anomaly',
                'username': username,
                'severity': 'high',
                'details': f'Too many failed logins: {failed_logins}',
                'ip': ip
            }
        
        return None
    
    def detect_export_anomaly(self, username: str, count: int) -> Dict:
        \"\"\"Phát hiện bất thường xuất dữ liệu\"\"\"
        threshold = self._thresholds['data_export']['max']
        
        if count >= threshold:
            return {
                'type': 'export_anomaly',
                'username': username,
                'severity': 'high',
                'details': f'Mass data export detected: {count} items'
            }
        
        return None
    
    def detect_failed_action_anomaly(self, username: str, action: str) -> Dict:
        \"\"\"Phát hiện bất thường hành động thất bại\"\"\"
        failed = self._count_events(username, f'{action}_failed', 300)
        
        if failed >= self._thresholds['failed_actions']['max']:
            return {
                'type': 'failed_action_anomaly',
                'username': username,
                'action': action,
                'severity': 'medium',
                'details': f'Too many failed {action}: {failed}'
            }
        
        return None
    
    def detect_sensitive_access_anomaly(self, username: str, resource: str) -> Dict:
        \"\"\"Phát hiện bất thường truy cập nhạy cảm\"\"\"
        accesses = self._count_events(username, 'sensitive_access', 60)
        
        if accesses >= self._thresholds['sensitive_access']['max']:
            return {
                'type': 'sensitive_access_anomaly',
                'username': username,
                'resource': resource,
                'severity': 'critical',
                'details': f'Sensitive data accessed {accesses} times'
            }
        
        return None
    
    def _count_events(self, username: str, event_type: str, time_window: int) -> int:
        \"\"\"Đếm sự kiện trong khoảng thời gian\"\"\"
        # Giả lập - thực tế lấy từ database
        return 0
    
    def detect_user_behavior_anomaly(self, username: str, current_behavior: Dict) -> List[Dict]:
        \"\"\"Phát hiện bất thường hành vi\"\"\"
        anomalies = []
        
        # So sánh với lịch sử
        if username in self._history:
            history = self._history[username]
            
            # Kiểm tra thay đổi đột ngột
            if current_behavior.get('activity_count', 0) > history.get('avg_activity', 0) * 3:
                anomalies.append({
                    'type': 'sudden_activity_change',
                    'username': username,
                    'severity': 'medium',
                    'details': 'Sudden increase in activity'
                })
        
        return anomalies
    
    def update_history(self, username: str, behavior: Dict):
        \"\"\"Cập nhật lịch sử\"\"\"
        if username not in self._history:
            self._history[username] = {
                'history': [],
                'avg_activity': 0
            }
        
        self._history[username]['history'].append(behavior)
        
        # Giới hạn lịch sử
        if len(self._history[username]['history']) > 30:
            self._history[username]['history'] = self._history[username]['history'][-30:]
        
        # Tính trung bình
        activities = [h.get('activity_count', 0) for h in self._history[username]['history']]
        self._history[username]['avg_activity'] = statistics.mean(activities) if activities else 0
    
    def get_anomalies(self, username: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách bất thường\"\"\"
        # Trả về danh sách anomalies
        return []
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_users': len(self._history),
            'thresholds': self._thresholds
        }
