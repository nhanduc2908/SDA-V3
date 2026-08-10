\"\"\"
TASK ENGINE - Dong co quan ly cong viec
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta
import json


class TaskEngine:
    \"\"\"Engine xử lý task\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._tasks = {}
        self._comments = {}
        self._history = {}
        self._templates = {}
        self._dependencies = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo task engine\"\"\"
        try:
            self._create_default_templates()
            self._initialized = True
            self.logger.info("TaskEngine initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize TaskEngine: {e}")
            return False
    
    def _create_default_templates(self):
        \"\"\"Tạo template mặc định\"\"\"
        from .models.task_template import TaskTemplate
        
        templates = [
            TaskTemplate(
                name="Monthly Report Task",
                title_template="Generate {month} {year} Report",
                description_template="Generate and review {month} {year} report",
                default_category="report",
                default_priority="high",
                created_by="system"
            ),
            TaskTemplate(
                name="Review Task",
                title_template="Review {item}",
                description_template="Review {item} for quality assurance",
                default_category="review",
                default_priority="medium",
                created_by="system"
            ),
            TaskTemplate(
                name="Approval Task",
                title_template="Approve {item}",
                description_template="Approve {item} before publishing",
                default_category="approval",
                default_priority="urgent",
                created_by="system"
            )
        ]
        
        for template in templates:
            self._templates[template.id] = template.dict()
    
    def create_task(self, data: Dict) -> Dict:
        \"\"\"Tạo task mới\"\"\"
        from .models.task import Task
        
        try:
            task = Task(**data)
            self._tasks[task.id] = task.dict()
            
            # Log history
            self._add_history(task.id, 'created', 'Task created', None, task.dict(), task.created_by)
            
            self.logger.info(f"Task created: {task.id}")
            return task.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to create task: {e}")
            return {'error': str(e)}
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        \"\"\"Lấy task\"\"\"
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Dict]:
        \"\"\"Lấy tất cả tasks\"\"\"
        return list(self._tasks.values())
    
    def update_task(self, task_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật task\"\"\"
        if task_id not in self._tasks:
            return None
        
        task = self._tasks[task_id]
        old_status = task.get('status')
        
        for key, value in data.items():
            if key in task:
                if key == 'status' and value != old_status:
                    # Cập nhật thời gian khi status thay đổi
                    if value == 'in_progress' and not task.get('started_at'):
                        task['started_at'] = datetime.now().isoformat()
                    elif value == 'completed' and not task.get('completed_at'):
                        task['completed_at'] = datetime.now().isoformat()
                
                # Lưu lịch sử thay đổi
                if task.get(key) != value:
                    self._add_history(
                        task_id,
                        'updated',
                        f"{key} changed",
                        task.get(key),
                        value,
                        data.get('updated_by', 'system')
                    )
                
                task[key] = value
        
        task['updated_at'] = datetime.now().isoformat()
        self.logger.info(f"Task updated: {task_id}")
        return task
    
    def delete_task(self, task_id: str) -> bool:
        \"\"\"Xóa task\"\"\"
        if task_id in self._tasks:
            del self._tasks[task_id]
            self.logger.info(f"Task deleted: {task_id}")
            return True
        return False
    
    def _add_history(self, task_id: str, event_type: str, description: str, old_value: Any, new_value: Any, actor: str):
        \"\"\"Thêm lịch sử\"\"\"
        from .models.task_history import TaskHistory
        
        history = TaskHistory(
            task_id=task_id,
            event_type=event_type,
            event_description=description,
            old_value=old_value,
            new_value=new_value,
            actor=actor
        )
        self._history[history.id] = history.dict()
    
    def get_task_history(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử task\"\"\"
        return [h for h in self._history.values() if h.get('task_id') == task_id]
    
    def add_comment(self, data: Dict) -> Dict:
        \"\"\"Thêm bình luận\"\"\"
        from .models.task_comment import TaskComment
        
        try:
            comment = TaskComment(**data)
            self._comments[comment.id] = comment.dict()
            
            # Cập nhật task comments
            task = self._tasks.get(comment.task_id)
            if task:
                task['comments'] = task.get('comments', []) + [comment.id]
            
            self.logger.info(f"Comment added to task {comment.task_id}")
            return comment.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to add comment: {e}")
            return {'error': str(e)}
    
    def get_task_comments(self, task_id: str) -> List[Dict]:
        \"\"\"Lấy bình luận của task\"\"\"
        return [c for c in self._comments.values() if c.get('task_id') == task_id]
    
    def get_tasks_by_assignee(self, assignee: str) -> List[Dict]:
        \"\"\"Lấy tasks theo người được giao\"\"\"
        return [t for t in self._tasks.values() if t.get('assignee') == assignee]
    
    def get_tasks_by_status(self, status: str) -> List[Dict]:
        \"\"\"Lấy tasks theo status\"\"\"
        return [t for t in self._tasks.values() if t.get('status') == status]
    
    def get_tasks_by_priority(self, priority: str) -> List[Dict]:
        \"\"\"Lấy tasks theo priority\"\"\"
        return [t for t in self._tasks.values() if t.get('priority') == priority]
    
    def get_tasks_by_category(self, category: str) -> List[Dict]:
        \"\"\"Lấy tasks theo category\"\"\"
        return [t for t in self._tasks.values() if t.get('category') == category]
    
    def get_overdue_tasks(self) -> List[Dict]:
        \"\"\"Lấy tasks quá hạn\"\"\"
        now = datetime.now()
        overdue = []
        
        for task in self._tasks.values():
            due_date = task.get('due_date')
            if due_date and task.get('status') not in ['completed', 'cancelled']:
                due_datetime = datetime.fromisoformat(due_date)
                if due_datetime < now:
                    overdue.append(task)
        
        return overdue
    
    def get_tasks_due_soon(self, days: int = 3) -> List[Dict]:
        \"\"\"Lấy tasks sắp đến hạn\"\"\"
        now = datetime.now()
        due_soon = []
        deadline = now + timedelta(days=days)
        
        for task in self._tasks.values():
            due_date = task.get('due_date')
            if due_date and task.get('status') not in ['completed', 'cancelled']:
                due_datetime = datetime.fromisoformat(due_date)
                if now <= due_datetime <= deadline:
                    due_soon.append(task)
        
        return due_soon
    
    def get_task_statistics(self) -> Dict:
        \"\"\"Lấy thống kê task\"\"\"
        tasks = self._tasks.values()
        
        return {
            'total': len(tasks),
            'by_status': self._count_by_field('status'),
            'by_priority': self._count_by_field('priority'),
            'by_category': self._count_by_field('category'),
            'completed': len([t for t in tasks if t.get('status') == 'completed']),
            'in_progress': len([t for t in tasks if t.get('status') == 'in_progress']),
            'pending': len([t for t in tasks if t.get('status') == 'pending']),
            'overdue': len(self.get_overdue_tasks()),
            'due_soon': len(self.get_tasks_due_soon()),
            'total_comments': len(self._comments),
            'total_history': len(self._history)
        }
    
    def _count_by_field(self, field: str) -> Dict:
        \"\"\"Đếm theo field\"\"\"
        counts = {}
        for task in self._tasks.values():
            value = task.get(field, 'unknown')
            counts[value] = counts.get(value, 0) + 1
        return counts
    
    def search_tasks(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm tasks\"\"\"
        results = []
        query = query.lower()
        
        for task in self._tasks.values():
            if (query in task.get('title', '').lower() or 
                query in task.get('description', '').lower() or
                any(query in tag.lower() for tag in task.get('tags', []))):
                results.append(task)
        
        return results
    
    def create_from_template(self, template_id: str, context: Dict, created_by: str) -> Optional[Dict]:
        \"\"\"Tạo task từ template\"\"\"
        template = self._templates.get(template_id)
        if not template:
            return {'error': 'Template not found'}
        
        # Render title
        title = template.get('title_template', '')
        for key, value in context.items():
            title = title.replace(f"{{{key}}}", str(value))
        
        # Render description
        description = template.get('description_template', '')
        if description:
            for key, value in context.items():
                description = description.replace(f"{{{key}}}", str(value))
        
        task_data = {
            'title': title,
            'description': description,
            'category': template.get('default_category', 'general'),
            'priority': template.get('default_priority', 'medium'),
            'assignee': template.get('default_assignee'),
            'assignee_role': template.get('default_assignee_role'),
            'estimated_hours': template.get('default_estimated_hours', 0),
            'tags': template.get('default_tags', []),
            'metadata': template.get('default_metadata', {}),
            'created_by': created_by
        }
        
        # Create task
        task = self.create_task(task_data)
        
        # Update template usage
        template['usage_count'] = template.get('usage_count', 0) + 1
        self._templates[template_id] = template
        
        return task
