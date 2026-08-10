\"\"\"
QUEUE MANAGER - Quan ly hang doi
\"\"\"

from typing import Dict, Any, List, Optional, Callable
import logging
from datetime import datetime


class QueueManager:
    \"\"\"Quản lý queue\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.engine = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from .queue_engine import QueueEngine
            self.engine = QueueEngine()
            self.engine.initialize()
            self._initialized = True
            self.logger.info("QueueManager initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize QueueManager: {e}")
            return False
    
    def publish(self, message_data: Dict) -> Dict:
        \"\"\"Đẩy message vào queue\"\"\"
        return self.engine.publish(message_data)
    
    def consume(self, queue_name: str, callback: Callable, worker_id: str = None) -> bool:
        \"\"\"Consume message\"\"\"
        return self.engine.consume(queue_name, callback, worker_id)
    
    def get_message(self, message_id: str) -> Optional[Dict]:
        \"\"\"Lấy message\"\"\"
        return self.engine.get_message(message_id)
    
    def get_queue_size(self, queue_name: str) -> int:
        \"\"\"Lấy kích thước queue\"\"\"
        return self.engine.get_queue_size(queue_name)
    
    def get_queue_statistics(self, queue_name: str) -> Dict:
        \"\"\"Lấy thống kê queue\"\"\"
        return self.engine.get_queue_statistics(queue_name)
    
    def get_all_statistics(self) -> Dict:
        \"\"\"Lấy thống kê tất cả queue\"\"\"
        return self.engine.get_all_statistics()
    
    def start_workers(self, queue_name: str, worker_count: int, callback: Callable):
        \"\"\"Khởi tạo nhiều workers\"\"\"
        self.engine.start_workers(queue_name, worker_count, callback)
    
    def stop_all(self):
        \"\"\"Dừng tất cả workers\"\"\"
        self.engine.stop_all()
    
    def get_dead_letter_messages(self) -> List[Dict]:
        \"\"\"Lấy dead letter messages\"\"\"
        return self.engine.get_dead_letter_messages()
    
    def requeue_dead_letter(self, message_id: str) -> bool:
        \"\"\"Requeue dead letter\"\"\"
        return self.engine.requeue_dead_letter(message_id)
    
    def process_report(self, report_id: str, format: str = "pdf", user: str = "system") -> Dict:
        \"\"\"Xử lý report qua queue\"\"\"
        message = {
            'queue_name': 'report',
            'payload': {
                'action': 'generate_report',
                'report_id': report_id,
                'format': format
            },
            'priority': 8,
            'created_by': user,
            'tags': ['report', 'generation']
        }
        return self.publish(message)
    
    def export_report(self, report_id: str, format: str = "pdf", user: str = "system") -> Dict:
        \"\"\"Export report qua queue\"\"\"
        message = {
            'queue_name': 'export',
            'payload': {
                'action': 'export_report',
                'report_id': report_id,
                'format': format
            },
            'priority': 7,
            'created_by': user,
            'tags': ['export', report_id]
        }
        return self.publish(message)
    
    def send_notification(self, recipient: str, subject: str, body: str, user: str = "system") -> Dict:
        \"\"\"Gửi notification qua queue\"\"\"
        message = {
            'queue_name': 'notification',
            'payload': {
                'action': 'send_email',
                'recipient': recipient,
                'subject': subject,
                'body': body
            },
            'priority': 5,
            'created_by': user,
            'tags': ['notification', 'email']
        }
        return self.publish(message)
    
    def process_batch(self, messages: List[Dict], queue_name: str = "default") -> Dict:
        \"\"\"Xử lý batch messages\"\"\"
        from .models.queue_batch import QueueBatch
        
        batch = QueueBatch(
            name=f"Batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            queue_name=queue_name,
            created_by='system'
        )
        
        published_messages = []
        for msg in messages:
            msg['queue_name'] = queue_name
            result = self.publish(msg)
            if 'error' not in result:
                published_messages.append(result['id'])
                batch.message_ids.append(result['id'])
        
        batch.total_messages = len(published_messages)
        
        return {
            'batch_id': batch.id,
            'total_messages': len(published_messages),
            'message_ids': published_messages
        }
    
    def get_dashboard(self) -> Dict:
        \"\"\"Lấy dashboard\"\"\"
        stats = self.get_all_statistics()
        dead_letter = self.get_dead_letter_messages()
        
        return {
            'statistics': stats,
            'dead_letter_count': len(dead_letter),
            'total_messages': stats.get('total_messages', 0),
            'active_workers': len([w for w in self.engine._workers.values()])
        }
