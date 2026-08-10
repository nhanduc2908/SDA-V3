\"\"\"
TEST QUEUE SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from queue.services.queue_manager import QueueManager
import logging
import time


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def process_message(message_data: Dict) -> Dict:
    \"\"\"Xử lý message\"\"\"
    print(f"Processing: {message_data.get('payload', {})}")
    time.sleep(0.5)  # Giả lập xử lý
    return {'status': 'processed', 'data': message_data}


def test_queue():
    print("=" * 60)
    print("TESTING QUEUE SYSTEM")
    print("=" * 60)
    
    print("\n1. Initializing Queue Manager...")
    queue_manager = QueueManager()
    success = queue_manager.initialize()
    print(f"   Result: {'SUCCESS' if success else 'FAILED'}")
    
    if not success:
        return
    
    print("\n2. Publishing Messages...")
    messages = []
    for i in range(5):
        msg = {
            'queue_name': 'default',
            'payload': {'task': f'Task_{i+1}', 'data': f'Data_{i+1}'},
            'priority': 5,
            'created_by': 'test_user'
        }
        result = queue_manager.publish(msg)
        messages.append(result)
        print(f"   Message {i+1} published: {result.get('id')}")
    
    print("\n3. Getting Queue Size...")
    size = queue_manager.get_queue_size('default')
    print(f"   Queue size: {size}")
    
    print("\n4. Processing Messages...")
    # Start worker to process messages
    queue_manager.consume('default', process_message)
    
    # Wait for processing
    time.sleep(3)
    
    print("\n5. Getting Statistics...")
    stats = queue_manager.get_all_statistics()
    print(f"   Total messages: {stats.get('total_messages', 0)}")
    
    # Print each queue stats
    for queue_name, queue_stats in stats.items():
        if queue_name not in ['workers', 'total_messages']:
            print(f"   {queue_name}: {queue_stats.get('total_messages', 0)} messages")
    
    print("\n6. Getting Dashboard...")
    dashboard = queue_manager.get_dashboard()
    print(f"   Total messages: {dashboard.get('total_messages', 0)}")
    print(f"   Dead letter count: {dashboard.get('dead_letter_count', 0)}")
    print(f"   Active workers: {dashboard.get('active_workers', 0)}")
    
    print("\n7. Testing Report Processing...")
    result = queue_manager.process_report('rpt123', 'pdf', 'admin')
    print(f"   Report processing queued: {result.get('id')}")
    
    print("\n8. Testing Export...")
    result = queue_manager.export_report('rpt123', 'excel', 'admin')
    print(f"   Export queued: {result.get('id')}")
    
    print("\n9. Testing Notification...")
    result = queue_manager.send_notification(
        'admin@example.com',
        'Test Notification',
        'This is a test notification from queue system',
        'system'
    )
    print(f"   Notification queued: {result.get('id')}")
    
    print("\n10. Testing Batch Processing...")
    batch_messages = [
        {'payload': {'task': f'Batch_Task_{i}', 'data': f'Data_{i}'}} 
        for i in range(3)
    ]
    batch_result = queue_manager.process_batch(batch_messages, 'default')
    print(f"   Batch processed: {batch_result.get('batch_id')}")
    print(f"   Total messages in batch: {batch_result.get('total_messages', 0)}")
    
    print("\n11. Getting Final Statistics...")
    final_stats = queue_manager.get_all_statistics()
    print(f"   Total messages: {final_stats.get('total_messages', 0)}")
    
    print("\n" + "=" * 60)
    print("TEST QUEUE COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    setup_logging()
    test_queue()
