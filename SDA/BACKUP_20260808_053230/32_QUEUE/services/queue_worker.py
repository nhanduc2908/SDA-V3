\"\"\"
QUEUE WORKER - Worker xu ly
\"\"\"

from typing import Dict, Any, Callable, Optional
import logging
import threading
import time
from datetime import datetime


class QueueWorker:
    \"\"\"Worker xử lý queue\"\"\"
    
    def __init__(self, queue_manager, queue_name: str, callback: Callable, worker_id: str = None):
        self.logger = logging.getLogger(__name__)
        self.queue_manager = queue_manager
        self.queue_name = queue_name
        self.callback = callback
        self.worker_id = worker_id or f"worker_{queue_name}_{int(time.time())}"
        self._running = False
        self._thread = None
    
    def start(self):
        \"\"\"Khởi tạo worker\"\"\"
        if self._running:
            return
        
        self._running = True
        self._thread = threading.Thread(target=self._run)
        self._thread.daemon = True
        self._thread.start()
        self.logger.info(f"Worker {self.worker_id} started on {self.queue_name}")
    
    def stop(self):
        \"\"\"Dừng worker\"\"\"
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self.logger.info(f"Worker {self.worker_id} stopped")
    
    def _run(self):
        \"\"\"Vòng lặp xử lý\"\"\"
        while self._running:
            try:
                # Consume từ queue
                self.queue_manager.consume(
                    self.queue_name,
                    self.callback,
                    self.worker_id
                )
                time.sleep(0.1)
            except Exception as e:
                self.logger.error(f"Worker error: {e}")
                time.sleep(1)
    
    def is_running(self) -> bool:
        \"\"\"Kiểm tra worker đang chạy\"\"\"
        return self._running
    
    def get_status(self) -> Dict:
        \"\"\"Lấy trạng thái worker\"\"\"
        return {
            'worker_id': self.worker_id,
            'queue_name': self.queue_name,
            'is_running': self._running,
            'started_at': self._thread.start_time if self._thread else None
        }
