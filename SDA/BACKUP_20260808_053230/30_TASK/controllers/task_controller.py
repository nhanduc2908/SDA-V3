\"\"\"
TASK CONTROLLER - Dieu khien cong viec
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class TaskController:
    \"\"\"Controller cho task\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.manager = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from ..task.services.task_manager import TaskManager
            self.manager = TaskManager()
            self.manager.initialize()
            self._initialized = True
            self.logger.info("TaskController initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize TaskController: {e}")
            return False
    
    def list_tasks(self, status: str = None, assignee: str = None) -> List[Dict]:
        \"\"\"Danh sách tasks\"\"\"
        if status:
            return self.manager.get_tasks_by_status(status)
        elif assignee:
            return self.manager.get_tasks_by_assignee(assignee)
        else:
            return self.manager.get_all_tasks()
    
    def create_task(self, data: Dict) -> Dict:
        \"\"\"Tạo task mới\"\"\"
        return self.manager.create_task(data)
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        \"\"\"Lấy task\"\"\"
        return self.manager.get_task(task_id)
    
    def update_task(self, task_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật task\"\"\"
        return self.manager.update_task(task_id, data)
    
    def delete_task(self, task_id: str) -> bool:
        \"\"\"Xóa task\"\"\"
        return self.manager.delete_task(task_id)
    
    def complete_task(self, task_id: str, completed_by: str, comment: str = None) -> Optional[Dict]:
        \"\"\"Hoàn thành task\"\"\"
        return self.manager.complete_task(task_id, completed_by, comment)
    
    def assign_task(self, task_id: str, assignee: str, assigned_by: str) -> Optional[Dict]:
        \"\"\"Gán task\"\"\"
        return self.manager.assign_task(task_id, assignee, assigned_by)
    
    def add_comment(self, data: Dict) -> Dict:
        \"\"\"Thêm bình luận\"\"\"
        return self.manager.add_comment(data)
    
    def get_comments(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy bình luận\"\"\"
        return self.manager.get_comments(task_id)
    
    def get_history(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử\"\"\"
        return self.manager.get_history(task_id)
    
    def get_overdue_tasks(self) -> List[Dict]:
        \"\"\"Lấy tasks quá hạn\"\"\"
        return self.manager.get_overdue_tasks()
    
    def get_tasks_due_soon(self, days: int = 3) -> List[Dict]:
        \"\"\"Lấy tasks sắp đến hạn\"\"\"
        return self.manager.get_tasks_due_soon(days)
    
    def get_my_tasks(self, user: str) -> List[Dict]:
        \"\"\"Lấy tasks của user\"\"\"
        return self.manager.get_tasks_by_assignee(user)
    
    def search_tasks(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm tasks\"\"\"
        return self.manager.search_tasks(query)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return self.manager.get_statistics()
    
    def get_templates(self) -> List[Dict]:
        \"\"\"Lấy templates\"\"\"
        return self.manager.get_templates()
    
    def create_from_template(self, template_id: str, context: Dict, created_by: str) -> Optional[Dict]:
        \"\"\"Tạo task từ template\"\"\"
        return self.manager.create_from_template(template_id, context, created_by)
    
    def add_subtask(self, parent_task_id: str, subtask_data: Dict) -> Optional[Dict]:
        \"\"\"Thêm subtask\"\"\"
        return self.manager.add_subtask(parent_task_id, subtask_data)
    
    def get_subtasks(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy subtasks\"\"\"
        task = self.manager.get_task(task_id)
        if not task:
            return []
        
        subtask_ids = task.get('subtasks', [])
        return [self.manager.get_task(sid) for sid in subtask_ids if self.manager.get_task(sid)]
    
    def get_dashboard(self, user: str) -> Dict:
        \"\"\"Lấy dashboard cho user\"\"\"
        tasks = self.manager.get_tasks_by_assignee(user)
        
        return {
            'total': len(tasks),
            'pending': len([t for t in tasks if t.get('status') == 'pending']),
            'in_progress': len([t for t in tasks if t.get('status') == 'in_progress']),
            'completed': len([t for t in tasks if t.get('status') == 'completed']),
            'overdue': len([t for t in tasks if t.get('status') not in ['completed', 'cancelled'] 
                           and t.get('due_date') and datetime.fromisoformat(t['due_date']) < datetime.now()]),
            'due_soon': len([t for t in tasks if t.get('status') not in ['completed', 'cancelled']
                           and t.get('due_date') and datetime.fromisoformat(t['due_date']) <= datetime.now() + timedelta(days=3)]),
            'high_priority': len([t for t in tasks if t.get('priority') in ['high', 'urgent', 'critical']]),
            'tasks': tasks
        }
