\"\"\"
WORKFLOW MANAGER - Quan ly quy trinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class WorkflowManager:
    \"\"\"Quản lý workflow\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.engine = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from .workflow_engine import WorkflowEngine
            self.engine = WorkflowEngine()
            self.engine.initialize()
            
            # Tạo default workflow
            self._create_default_workflows()
            
            self._initialized = True
            self.logger.info("WorkflowManager initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize WorkflowManager: {e}")
            return False
    
    def _create_default_workflows(self):
        \"\"\"Tạo workflow mặc định\"\"\"
        # Workflow phê duyệt báo cáo
        approval_workflow = {
            'name': 'Report Approval Workflow',
            'description': 'Standard workflow for report approval',
            'category': 'approval',
            'steps': [
                {'id': 'submit', 'name': 'Submit Report', 'action': 'submit'},
                {'id': 'review', 'name': 'Review Report', 'action': 'review'},
                {'id': 'approve', 'name': 'Approve Report', 'action': 'approve'},
                {'id': 'publish', 'name': 'Publish Report', 'action': 'publish'}
            ],
            'assignees': ['user1', 'user2'],
            'roles': ['manager', 'director'],
            'created_by': 'system'
        }
        self.engine.register_definition(approval_workflow)
        
        # Workflow review
        review_workflow = {
            'name': 'Document Review Workflow',
            'description': 'Workflow for document review',
            'category': 'review',
            'steps': [
                {'id': 'draft', 'name': 'Create Draft', 'action': 'create'},
                {'id': 'review', 'name': 'Review Document', 'action': 'review'},
                {'id': 'approve', 'name': 'Approve Document', 'action': 'approve'}
            ],
            'assignees': ['editor1', 'editor2'],
            'roles': ['editor', 'manager'],
            'created_by': 'system'
        }
        self.engine.register_definition(review_workflow)
    
    def start_workflow(self, definition_id: str, context: Dict, created_by: str) -> Dict:
        \"\"\"Khởi tạo workflow\"\"\"
        return self.engine.start_workflow(definition_id, context, created_by)
    
    def complete_task(self, task_id: str, action: str, comment: str = None) -> Dict:
        \"\"\"Hoàn thành task\"\"\"
        return self.engine.complete_task(task_id, action, comment)
    
    def get_instance(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin instance\"\"\"
        return self.engine.get_instance(instance_id)
    
    def get_tasks(self, instance_id: str) -> List[Dict]:
        \"\"\"Lấy tasks của instance\"\"\"
        return self.engine.get_tasks(instance_id)
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        \"\"\"Lấy task\"\"\"
        return self.engine.get_task(task_id)
    
    def get_definitions(self) -> List[Dict]:
        \"\"\"Lấy danh sách definitions\"\"\"
        return self.engine.get_definitions()
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return self.engine.get_statistics()
    
    def approve_report(self, report_id: str, approver: str, comment: str = None) -> Dict:
        \"\"\"Phê duyệt báo cáo\"\"\"
        # Tìm workflow instance cho report
        instances = self.engine._instances
        for instance in instances.values():
            if instance.get('entity_id') == report_id and instance.get('entity_type') == 'report':
                # Tìm task hiện tại
                tasks = self.get_tasks(instance['id'])
                pending_tasks = [t for t in tasks if t.get('status') == 'pending']
                
                if pending_tasks:
                    task = pending_tasks[0]
                    return self.complete_task(task['id'], 'approve', comment)
        
        return {'error': 'No pending workflow found for this report'}
    
    def reject_report(self, report_id: str, approver: str, comment: str) -> Dict:
        \"\"\"Từ chối báo cáo\"\"\"
        instances = self.engine._instances
        for instance in instances.values():
            if instance.get('entity_id') == report_id and instance.get('entity_type') == 'report':
                tasks = self.get_tasks(instance['id'])
                pending_tasks = [t for t in tasks if t.get('status') == 'pending']
                
                if pending_tasks:
                    task = pending_tasks[0]
                    return self.complete_task(task['id'], 'reject', comment)
        
        return {'error': 'No pending workflow found for this report'}
