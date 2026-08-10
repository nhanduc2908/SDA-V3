\"\"\"
TEST TASK SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task.services.task_manager import TaskManager
import logging
from datetime import datetime, timedelta


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_task():
    print("=" * 60)
    print("TESTING TASK SYSTEM")
    print("=" * 60)
    
    print("\n1. Initializing Task Manager...")
    task_manager = TaskManager()
    success = task_manager.initialize()
    print(f"   Result: {'SUCCESS' if success else 'FAILED'}")
    
    if not success:
        return
    
    print("\n2. Creating Task...")
    task_data = {
        'title': 'Generate Monthly Sales Report',
        'description': 'Generate and review monthly sales report for December',
        'category': 'report',
        'priority': 'high',
        'assignee': 'user1',
        'created_by': 'admin',
        'due_date': (datetime.now() + timedelta(days=5)).isoformat(),
        'estimated_hours': 4,
        'tags': ['report', 'sales', 'monthly']
    }
    
    task = task_manager.create_task(task_data)
    task_id = task.get('id')
    print(f"   Task created: {task_id}")
    print(f"   Title: {task.get('title')}")
    print(f"   Priority: {task.get('priority')}")
    
    print("\n3. Getting Task...")
    retrieved = task_manager.get_task(task_id)
    print(f"   Task found: {retrieved.get('title')}")
    print(f"   Status: {retrieved.get('status')}")
    
    print("\n4. Updating Task...")
    update_data = {
        'status': 'in_progress',
        'progress': 50
    }
    updated = task_manager.update_task(task_id, update_data)
    print(f"   Status: {updated.get('status')}")
    print(f"   Progress: {updated.get('progress')}%")
    
    print("\n5. Adding Comment...")
    comment = task_manager.add_comment({
        'task_id': task_id,
        'content': 'Task is in progress, will be done by Friday',
        'author': 'user1'
    })
    print(f"   Comment added: {comment.get('content')}")
    
    print("\n6. Getting Comments...")
    comments = task_manager.get_comments(task_id)
    print(f"   Total comments: {len(comments)}")
    
    print("\n7. Getting History...")
    history = task_manager.get_history(task_id)
    print(f"   Total history entries: {len(history)}")
    
    print("\n8. Getting Tasks by Assignee...")
    user_tasks = task_manager.get_tasks_by_assignee('user1')
    print(f"   Tasks assigned to user1: {len(user_tasks)}")
    
    print("\n9. Getting Statistics...")
    stats = task_manager.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\n10. Getting Overdue Tasks...")
    overdue = task_manager.get_overdue_tasks()
    print(f"   Overdue tasks: {len(overdue)}")
    
    print("\n11. Getting Tasks Due Soon...")
    due_soon = task_manager.get_tasks_due_soon()
    print(f"   Tasks due in 3 days: {len(due_soon)}")
    
    print("\n12. Completing Task...")
    completed = task_manager.complete_task(task_id, 'user1', 'Task completed successfully')
    if completed:
        print(f"   Task completed: {completed.get('status')}")
        print(f"   Progress: {completed.get('progress')}%")
    
    print("\n" + "=" * 60)
    print("TEST TASK COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    setup_logging()
    test_task()
