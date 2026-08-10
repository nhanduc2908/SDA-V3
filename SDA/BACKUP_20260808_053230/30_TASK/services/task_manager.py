\"\"\"
TASK MANAGER - Quan ly cong viec
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class TaskManager:
    \"\"\"Quản lý task\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.engine = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from .task_engine import TaskEngine
            self.engine = TaskEngine()
            self.engine.initialize()
            
            self._initialized = True
            self.logger.info("TaskManager initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize TaskManager: {e}")
            return False
    
    def create_task(self, data: Dict) -> Dict:
        \"\"\"Tạo task mới\"\"\"
        return self.engine.create_task(data)
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        \"\"\"Lấy task\"\"\"
        return self.engine.get_task(task_id)
    
    def get_all_tasks(self) -> List[Dict]:
        \"\"\"Lấy tất cả tasks\"\"\"
        return self.engine.get_all_tasks()
    
    def update_task(self, task_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật task\"\"\"
        return self.engine.update_task(task_id, data)
    
    def delete_task(self, task_id: str) -> bool:
        \"\"\"Xóa task\"\"\"
        return self.engine.delete_task(task_id)
    
    def add_comment(self, data: Dict) -> Dict:
        \"\"\"Thêm bình luận\"\"\"
        return self.engine.add_comment(data)
    
    def get_comments(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy bình luận\"\"\"
        return self.engine.get_task_comments(task_id)
    
    def get_history(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử\"\"\"
        return self.engine.get_task_history(task_id)
    
    def get_tasks_by_assignee(self, assignee: str) -> List[Dict]:
        \"\"\"Lấy tasks theo assignee\"\"\"
        return self.engine.get_tasks_by_assignee(assignee)
    
    def get_tasks_by_status(self, status: str) -> List[Dict]:
        \"\"\"Lấy tasks theo status\"\"\"
        return self.engine.get_tasks_by_status(status)
    
    def get_tasks_by_priority(self, priority: str) -> List[Dict]:
        \"\"\"Lấy tasks theo priority\"\"\"
        return self.engine.get_tasks_by_priority(priority)
    
    def get_tasks_by_category(self, category: str) -> List[Dict]:
        \"\"\"Lấy tasks theo category\"\"\"
        return self.engine.get_tasks_by_category(category)
    
    def get_overdue_tasks(self) -> List[Dict]:
        \"\"\"Lấy tasks quá hạn\"\"\"
        return self.engine.get_overdue_tasks()
    
    def get_tasks_due_soon(self, days: int = 3) -> List[Dict]:
        \"\"\"Lấy tasks sắp đến hạn\"\"\"
        return self.engine.get_tasks_due_soon(days)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return self.engine.get_task_statistics()
    
    def search_tasks(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm tasks\"\"\"
        return self.engine.search_tasks(query)
    
    def create_from_template(self, template_id: str, context: Dict, created_by: str) -> Optional[Dict]:
        \"\"\"Tạo task từ template\"\"\"
        return self.engine.create_from_template(template_id, context, created_by)
    
    def get_templates(self) -> List[Dict]:
        \"\"\"Lấy danh sách templates\"\"\"
        return list(self.engine._templates.values())
    
    def complete_task(self, task_id: str, completed_by: str, comment: str = None) -> Optional[Dict]:
        \"\"\"Hoàn thành task\"\"\"
        task = self.get_task(task_id)
        if not task:
            return None
        
        data = {
            'status': 'completed',
            'completed_at': datetime.now().isoformat(),
            'progress': 100,
            'updated_by': completed_by
        }
        
        if comment:
            # Thêm comment
            self.add_comment({
                'task_id': task_id,
                'content': f"Task completed: {comment}",
                'author': completed_by
            })
        
        return self.update_task(task_id, data)
    
    def assign_task(self, task_id: str, assignee: str, assigned_by: str) -> Optional[Dict]:
        \"\"\"Gán task cho người khác\"\"\"
        task = self.get_task(task_id)
        if not task:
            return None
        
        data = {
            'assignee': assignee,
            'updated_by': assigned_by
        }
        
        # Thêm comment
        self.add_comment({
            'task_id': task_id,
            'content': f"Task assigned to {assignee}",
            'author': assigned_by
        })
        
        return self.update_task(task_id, data)
    
    def add_subtask(self, parent_task_id: str, subtask_data: Dict) -> Optional[Dict]:
        \"\"\"Thêm subtask\"\"\"
        parent = self.get_task(parent_task_id)
        if not parent:
            return None
        
        subtask_data['parent_task_id'] = parent_task_id
        subtask = self.create_task(subtask_data)
        
        # Cập nhật parent
        parent['subtasks'] = parent.get('subtasks', []) + [subtask['id']]
        self.update_task(parent_task_id, {'subtasks': parent['subtasks']})
        
        return subtask
