\"\"\"
QUEUE ENGINE - Dong co hang doi
\"\"\"

from typing import Dict, Any, List, Optional, Callable
import logging
import threading
import time
import queue
from datetime import datetime, timedelta
import json
import uuid


class QueueEngine:
    \"\"\"Engine xử lý queue\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._queues = {}
        self._messages = {}
        self._workers = {}
        self._processors = {}
        self._running = False
        self._threads = []
        self._initialized = False
        self._lock = threading.Lock()
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo queue engine\"\"\"
        try:
            self._create_default_queues()
            self._initialized = True
            self.logger.info("QueueEngine initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize QueueEngine: {e}")
            return False
    
    def _create_default_queues(self):
        \"\"\"Tạo queue mặc định\"\"\"
        self._queues = {
            'default': queue.Queue(),
            'priority': queue.PriorityQueue(),
            'report': queue.Queue(),
            'export': queue.Queue(),
            'notification': queue.Queue(),
            'dead_letter': queue.Queue()
        }
    
    def publish(self, message_data: Dict) -> Dict:
        \"\"\"Đẩy message vào queue\"\"\"
        from .models.queue_message import QueueMessage
        
        try:
            message = QueueMessage(**message_data)
            queue_name = message.queue_name
            
            if queue_name not in self._queues:
                self._queues[queue_name] = queue.Queue()
            
            # Add to queue
            if message.priority > 0 and queue_name == 'priority':
                self._queues[queue_name].put((-message.priority, message.id, message))
            else:
                self._queues[queue_name].put(message)
            
            self._messages[message.id] = message.dict()
            self.logger.info(f"Message published: {message.id} to {queue_name}")
            
            return message.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to publish message: {e}")
            return {'error': str(e)}
    
    def consume(self, queue_name: str, callback: Callable, worker_id: str = None) -> bool:
        \"\"\"Consume message từ queue\"\"\"
        if queue_name not in self._queues:
            self.logger.error(f"Queue {queue_name} not found")
            return False
        
        worker_id = worker_id or str(uuid.uuid4())[:8]
        
        def worker_function():
            while self._running:
                try:
                    # Lấy message từ queue
                    if queue_name == 'priority':
                        _, _, message = self._queues[queue_name].get(timeout=1)
                    else:
                        message = self._queues[queue_name].get(timeout=1)
                    
                    # Update message status
                    message_id = message.id
                    self._messages[message_id]['status'] = 'processing'
                    self._messages[message_id]['started_at'] = datetime.now().isoformat()
                    self._messages[message_id]['worker_id'] = worker_id
                    self._messages[message_id]['delivery_count'] += 1
                    
                    if not self._messages[message_id].get('first_delivery_at'):
                        self._messages[message_id]['first_delivery_at'] = datetime.now().isoformat()
                    
                    self._messages[message_id]['last_delivery_at'] = datetime.now().isoformat()
                    
                    try:
                        # Execute callback
                        start_time = datetime.now()
                        result = callback(message.dict())
                        duration = (datetime.now() - start_time).total_seconds()
                        
                        # Update success
                        self._messages[message_id]['status'] = 'completed'
                        self._messages[message_id]['completed_at'] = datetime.now().isoformat()
                        self._messages[message_id]['process_duration'] = duration
                        self._messages[message_id]['result'] = result
                        
                        self.logger.info(f"Message processed: {message_id}")
                        
                    except Exception as e:
                        error_msg = str(e)
                        self.logger.error(f"Message processing failed: {message_id} - {error_msg}")
                        
                        # Update failure
                        retry_count = self._messages[message_id].get('retry_count', 0)
                        max_retries = self._messages[message_id].get('max_retries', 3)
                        
                        if retry_count < max_retries:
                            # Retry
                            self._messages[message_id]['status'] = 'retry'
                            self._messages[message_id]['retry_count'] = retry_count + 1
                            self._messages[message_id]['last_error'] = error_msg
                            
                            # Re-publish after delay
                            retry_delay = self._messages[message_id].get('retry_delay', 60)
                            threading.Timer(retry_delay, self._retry_message, args=[message_id]).start()
                            
                            self.logger.warning(f"Message retry scheduled: {message_id} (attempt {retry_count + 1})")
                        else:
                            # Move to dead letter
                            self._messages[message_id]['status'] = 'dead_letter'
                            self._messages[message_id]['completed_at'] = datetime.now().isoformat()
                            self._messages[message_id]['error_details'] = {
                                'error': error_msg,
                                'retry_count': retry_count,
                                'max_retries': max_retries
                            }
                            
                            # Add to dead letter queue
                            self._queues['dead_letter'].put(self._messages[message_id])
                            
                            self.logger.error(f"Message moved to dead letter: {message_id}")
                    
                except queue.Empty:
                    continue
                except Exception as e:
                    self.logger.error(f"Worker error: {e}")
        
        # Start worker thread
        worker_thread = threading.Thread(target=worker_function)
        worker_thread.daemon = True
        worker_thread.start()
        
        self._workers[worker_id] = {
            'id': worker_id,
            'queue': queue_name,
            'thread': worker_thread,
            'started_at': datetime.now().isoformat()
        }
        
        self.logger.info(f"Worker started: {worker_id} on {queue_name}")
        return True
    
    def _retry_message(self, message_id: str):
        \"\"\"Thử lại message\"\"\"
        message = self._messages.get(message_id)
        if not message:
            return
        
        # Re-publish to queue
        queue_name = message.get('queue_name')
        if queue_name in self._queues:
            self._queues[queue_name].put(QueueMessage(**message))
            self.logger.info(f"Message retry queued: {message_id}")
    
    def get_message(self, message_id: str) -> Optional[Dict]:
        \"\"\"Lấy message\"\"\"
        return self._messages.get(message_id)
    
    def get_queue_size(self, queue_name: str) -> int:
        \"\"\"Lấy kích thước queue\"\"\"
        if queue_name in self._queues:
            return self._queues[queue_name].qsize()
        return 0
    
    def get_queue_statistics(self, queue_name: str) -> Dict:
        \"\"\"Lấy thống kê queue\"\"\"
        messages = [m for m in self._messages.values() if m.get('queue_name') == queue_name]
        
        total = len(messages)
        pending = len([m for m in messages if m.get('status') == 'pending'])
        processing = len([m for m in messages if m.get('status') == 'processing'])
        completed = len([m for m in messages if m.get('status') == 'completed'])
        failed = len([m for m in messages if m.get('status') == 'failed'])
        retry = len([m for m in messages if m.get('status') == 'retry'])
        dead_letter = len([m for m in messages if m.get('status') == 'dead_letter'])
        
        # Calculate averages
        durations = [m.get('process_duration', 0) for m in messages if m.get('process_duration')]
        avg_duration = sum(durations) / len(durations) if durations else 0
        
        return {
            'queue_name': queue_name,
            'total_messages': total,
            'pending': pending,
            'processing': processing,
            'completed': completed,
            'failed': failed,
            'retry': retry,
            'dead_letter': dead_letter,
            'avg_process_time': avg_duration,
            'queue_size': self.get_queue_size(queue_name),
            'active_workers': len([w for w in self._workers.values() if w.get('queue') == queue_name])
        }
    
    def get_all_statistics(self) -> Dict:
        \"\"\"Lấy thống kê tất cả queue\"\"\"
        stats = {}
        for queue_name in self._queues.keys():
            stats[queue_name] = self.get_queue_statistics(queue_name)
        
        stats['workers'] = len(self._workers)
        stats['total_messages'] = len(self._messages)
        
        return stats
    
    def start_workers(self, queue_name: str, worker_count: int, callback: Callable):
        \"\"\"Khởi tạo nhiều workers\"\"\"
        for i in range(worker_count):
            self.consume(queue_name, callback, f"worker_{queue_name}_{i+1}")
    
    def stop_all(self):
        \"\"\"Dừng tất cả workers\"\"\"
        self._running = False
        for worker_id, worker in self._workers.items():
            self.logger.info(f"Stopping worker: {worker_id}")
        
        self._workers.clear()
        self.logger.info("All workers stopped")
    
    def get_dead_letter_messages(self) -> List[Dict]:
        \"\"\"Lấy messages từ dead letter queue\"\"\"
        return [m for m in self._messages.values() if m.get('status') == 'dead_letter']
    
    def requeue_dead_letter(self, message_id: str) -> bool:
        \"\"\"Đưa message từ dead letter về queue\"\"\"
        message = self._messages.get(message_id)
        if not message or message.get('status') != 'dead_letter':
            return False
        
        # Reset status
        message['status'] = 'pending'
        message['retry_count'] = 0
        message['error_details'] = None
        
        # Re-publish
        queue_name = message.get('queue_name')
        if queue_name in self._queues:
            self._queues[queue_name].put(QueueMessage(**message))
            self.logger.info(f"Message requeued from dead letter: {message_id}")
            return True
        
        return False
