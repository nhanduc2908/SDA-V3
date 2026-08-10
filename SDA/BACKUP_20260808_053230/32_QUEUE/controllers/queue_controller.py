\"\"\"
QUEUE CONTROLLER - Dieu khien hang doi
\"\"\"

from typing import Dict, Any, List, Optional, Callable
import logging


class QueueController:
    \"\"\"Controller cho queue\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.manager = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from ..queue.services.queue_manager import QueueManager
            self.manager = QueueManager()
            self.manager.initialize()
            self._initialized = True
            self.logger.info("QueueController initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize QueueController: {e}")
            return False
    
    def publish(self, message_data: Dict) -> Dict:
        \"\"\"Đẩy message vào queue\"\"\"
        return self.manager.publish(message_data)
    
    def consume(self, queue_name: str, callback: Callable, worker_id: str = None) -> bool:
        \"\"\"Consume message\"\"\"
        return self.manager.consume(queue_name, callback, worker_id)
    
    def get_message(self, message_id: str) -> Optional[Dict]:
        \"\"\"Lấy message\"\"\"
        return self.manager.get_message(message_id)
    
    def get_queue_size(self, queue_name: str) -> int:
        \"\"\"Lấy kích thước queue\"\"\"
        return self.manager.get_queue_size(queue_name)
    
    def get_queue_statistics(self, queue_name: str) -> Dict:
        \"\"\"Lấy thống kê queue\"\"\"
        return self.manager.get_queue_statistics(queue_name)
    
    def get_all_statistics(self) -> Dict:
        \"\"\"Lấy thống kê tất cả queue\"\"\"
        return self.manager.get_all_statistics()
    
    def get_dead_letter_messages(self) -> List[Dict]:
        \"\"\"Lấy dead letter messages\"\"\"
        return self.manager.get_dead_letter_messages()
    
    def requeue_dead_letter(self, message_id: str) -> bool:
        \"\"\"Requeue dead letter\"\"\"
        return self.manager.requeue_dead_letter(message_id)
    
    def get_dashboard(self) -> Dict:
        \"\"\"Lấy dashboard\"\"\"
        return self.manager.get_dashboard()
    
    def process_report(self, report_id: str, format: str = "pdf", user: str = "system") -> Dict:
        \"\"\"Xử lý report\"\"\"
        return self.manager.process_report(report_id, format, user)
    
    def export_report(self, report_id: str, format: str = "pdf", user: str = "system") -> Dict:
        \"\"\"Export report\"\"\"
        return self.manager.export_report(report_id, format, user)
    
    def send_notification(self, recipient: str, subject: str, body: str, user: str = "system") -> Dict:
        \"\"\"Gửi notification\"\"\"
        return self.manager.send_notification(recipient, subject, body, user)
    
    def process_batch(self, messages: List[Dict], queue_name: str = "default") -> Dict:
        \"\"\"Xử lý batch\"\"\"
        return self.manager.process_batch(messages, queue_name)
    
    def get_queue_names(self) -> List[str]:
        \"\"\"Lấy danh sách queue names\"\"\"
        stats = self.manager.get_all_statistics()
        return [k for k in stats.keys() if k not in ['workers', 'total_messages']]
    
    def clear_queue(self, queue_name: str) -> bool:
        \"\"\"Xóa queue\"\"\"
        try:
            if queue_name in self.manager.engine._queues:
                self.manager.engine._queues[queue_name] = queue.Queue()
                self.logger.info(f"Queue cleared: {queue_name}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"Failed to clear queue: {e}")
            return False
