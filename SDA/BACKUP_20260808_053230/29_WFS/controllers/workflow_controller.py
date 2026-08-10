\"\"\"
WFS CONTROLLER - Dieu khien quy trinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class WorkflowController:
    \"\"\"Controller cho workflow\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.manager = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from ..wfs.services.workflow_manager import WorkflowManager
            self.manager = WorkflowManager()
            self.manager.initialize()
            self._initialized = True
            self.logger.info("WorkflowController initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize WorkflowController: {e}")
            return False
    
    def list_workflows(self) -> List[Dict]:
        \"\"\"Danh sách workflow definitions\"\"\"
        return self.manager.get_definitions()
    
    def create_workflow(self, data: Dict) -> Dict:
        \"\"\"Tạo workflow mới\"\"\"
        return self.manager.engine.register_definition(data)
    
    def start_workflow(self, definition_id: str, context: Dict, created_by: str) -> Dict:
        \"\"\"Khởi tạo workflow\"\"\"
        return self.manager.start_workflow(definition_id, context, created_by)
    
    def get_instance(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin instance\"\"\"
        return self.manager.get_instance(instance_id)
    
    def get_tasks(self, instance_id: str) -> List[Dict]:
        \"\"\"Lấy tasks\"\"\"
        return self.manager.get_tasks(instance_id)
    
    def complete_task(self, task_id: str, action: str, comment: str = None) -> Dict:
        \"\"\"Hoàn thành task\"\"\"
        return self.manager.complete_task(task_id, action, comment)
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        \"\"\"Lấy task\"\"\"
        return self.manager.get_task(task_id)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return self.manager.get_statistics()
    
    def get_my_tasks(self, user: str) -> List[Dict]:
        \"\"\"Lấy tasks của user\"\"\"
        all_tasks = []
        for task in self.manager.engine._tasks.values():
            if task.get('assignee') == user or task.get('assignee_role') == user:
                all_tasks.append(task)
        return all_tasks
    
    def get_pending_tasks(self) -> List[Dict]:
        \"\"\"Lấy tasks đang chờ\"\"\"
        return [t for t in self.manager.engine._tasks.values() if t.get('status') == 'pending']
    
    def get_completed_tasks(self) -> List[Dict]:
        \"\"\"Lấy tasks đã hoàn thành\"\"\"
        return [t for t in self.manager.engine._tasks.values() if t.get('status') == 'completed']
    
    def get_rejected_tasks(self) -> List[Dict]:
        \"\"\"Lấy tasks bị từ chối\"\"\"
        return [t for t in self.manager.engine._tasks.values() if t.get('status') == 'rejected']
    
    def get_workflow_by_entity(self, entity_id: str, entity_type: str) -> Optional[Dict]:
        \"\"\"Lấy workflow theo entity\"\"\"
        for instance in self.manager.engine._instances.values():
            if instance.get('entity_id') == entity_id and instance.get('entity_type') == entity_type:
                return instance
        return None
    
    def cancel_workflow(self, instance_id: str, reason: str) -> bool:
        \"\"\"Hủy workflow\"\"\"
        instance = self.manager.get_instance(instance_id)
        if not instance:
            return False
        
        instance['status'] = 'cancelled'
        instance['comment'] = reason
        instance['updated_at'] = datetime.now().isoformat()
        return True
