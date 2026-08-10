\"\"\"
BEHAVIOR ANALYZER - Phan tich hanh vi
\"\"\"

from typing import Dict, Any, List
from datetime import datetime, timedelta
import logging
import json


class BehaviorAnalyzer:
    \"\"\"Phân tích hành vi người dùng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._user_activity = {}
        self._patterns = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("BehaviorAnalyzer initialized")
        return True
    
    def record_activity(self, username: str, action: str, resource: str, data: Dict = None):
        \"\"\"Ghi nhận hoạt động\"\"\"
        if username not in self._user_activity:
            self._user_activity[username] = []
        
        activity = {
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'resource': resource,
            'data': data or {},
            'session_id': data.get('session_id') if data else None
        }
        
        self._user_activity[username].append(activity)
        
        # Giới hạn lưu trữ
        if len(self._user_activity[username]) > 1000:
            self._user_activity[username] = self._user_activity[username][-1000:]
    
    def analyze_user(self, username: str, days: int = 7) -> Dict[str, Any]:
        \"\"\"Phân tích hành vi user\"\"\"
        if username not in self._user_activity:
            return {'error': 'User not found'}
        
        activities = self._user_activity[username]
        cutoff = datetime.now() - timedelta(days=days)
        
        recent = [
            a for a in activities
            if datetime.fromisoformat(a['timestamp']) >= cutoff
        ]
        
        # Thống kê action
        action_counts = {}
        resource_counts = {}
        
        for activity in recent:
            action = activity['action']
            resource = activity['resource']
            action_counts[action] = action_counts.get(action, 0) + 1
            resource_counts[resource] = resource_counts.get(resource, 0) + 1
        
        # Mẫu hoạt động
        time_patterns = self._analyze_time_patterns(recent)
        
        return {
            'username': username,
            'total_activities': len(recent),
            'action_counts': action_counts,
            'resource_counts': resource_counts,
            'time_patterns': time_patterns,
            'most_active_hour': self._get_most_active_hour(recent),
            'session_count': self._get_session_count(recent)
        }
    
    def _analyze_time_patterns(self, activities: List[Dict]) -> Dict[str, int]:
        \"\"\"Phân tích mẫu thời gian\"\"\"
        patterns = {'morning': 0, 'afternoon': 0, 'evening': 0, 'night': 0}
        
        for activity in activities:
            dt = datetime.fromisoformat(activity['timestamp'])
            hour = dt.hour
            
            if 6 <= hour < 12:
                patterns['morning'] += 1
            elif 12 <= hour < 17:
                patterns['afternoon'] += 1
            elif 17 <= hour < 22:
                patterns['evening'] += 1
            else:
                patterns['night'] += 1
        
        return patterns
    
    def _get_most_active_hour(self, activities: List[Dict]) -> int:
        \"\"\"Lấy giờ hoạt động nhiều nhất\"\"\"
        hour_counts = {}
        for activity in activities:
            dt = datetime.fromisoformat(activity['timestamp'])
            hour = dt.hour
            hour_counts[hour] = hour_counts.get(hour, 0) + 1
        
        if not hour_counts:
            return 0
        
        return max(hour_counts, key=hour_counts.get)
    
    def _get_session_count(self, activities: List[Dict]) -> int:
        \"\"\"Lấy số lượng session\"\"\"
        sessions = set()
        for activity in activities:
            session_id = activity.get('session_id')
            if session_id:
                sessions.add(session_id)
        return len(sessions)
    
    def detect_anomalies(self, username: str) -> List[Dict]:
        \"\"\"Phát hiện bất thường\"\"\"
        anomalies = []
        
        if username not in self._user_activity:
            return anomalies
        
        activities = self._user_activity[username]
        
        # Phát hiện đăng nhập bất thường
        login_activities = [
            a for a in activities if a['action'] == 'login'
        ]
        
        if len(login_activities) > 10:
            anomalies.append({
                'type': 'frequent_logins',
                'username': username,
                'count': len(login_activities),
                'severity': 'medium',
                'description': f"User {username} has {len(login_activities)} logins"
            })
        
        # Phát hiện hoạt động ngoài giờ
        for activity in activities[-50:]:
            dt = datetime.fromisoformat(activity['timestamp'])
            if 22 <= dt.hour or dt.hour < 6:
                anomalies.append({
                    'type': 'unusual_hour_activity',
                    'username': username,
                    'time': activity['timestamp'],
                    'action': activity['action'],
                    'severity': 'low',
                    'description': f"Unusual activity at {dt.hour}:{dt.minute}"
                })
                break
        
        return anomalies
    
    def get_patterns(self, username: str) -> Dict[str, Any]:
        \"\"\"Lấy mẫu hành vi\"\"\"
        if username not in self._user_activity:
            return {}
        
        return self.analyze_user(username)
    
    def get_all_patterns(self) -> Dict[str, Any]:
        \"\"\"Lấy mẫu hành vi của tất cả user\"\"\"
        patterns = {}
        for username in self._user_activity:
            patterns[username] = self.analyze_user(username)
        return patterns
