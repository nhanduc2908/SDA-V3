\"\"\"
DOCUMENT WORKFLOW - Quy trinh tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class DocumentWorkflow:
    \"\"\"Quản lý quy trình tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._workflows = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_workflows()
        self._initialized = True
        self.logger.info("DocumentWorkflow initialized")
        return True
    
    def _load_default_workflows(self):
        \"\"\"Tải workflow mặc định\"\"\"
        self._workflows = {
            'document_approval': {
                'name': 'Document Approval',
                'steps': [
                    {'name': 'Draft', 'action': 'create', 'role': 'author'},
                    {'name': 'Review', 'action': 'review', 'role': 'reviewer'},
                    {'name': 'Approve', 'action': 'approve', 'role': 'approver'},
                    {'name': 'Publish', 'action': 'publish', 'role': 'publisher'}
                ]
            },
            'document_review': {
                'name': 'Document Review',
                'steps': [
                    {'name': 'Submit', 'action': 'submit', 'role': 'author'},
                    {'name': 'Review', 'action': 'review', 'role': 'reviewer'},
                    {'name': 'Feedback', 'action': 'feedback', 'role': 'author'},
                    {'name': 'Finalize', 'action': 'finalize', 'role': 'reviewer'}
                ]
            }
        }
    
    def get_workflow(self, workflow_id: str) -> Optional[Dict]:
        \"\"\"Lấy workflow\"\"\"
        return self._workflows.get(workflow_id)
    
    def get_all_workflows(self) -> Dict:
        \"\"\"Lấy tất cả workflows\"\"\"
        return self._workflows
    
    def add_workflow(self, workflow_id: str, workflow: Dict) -> bool:
        \"\"\"Thêm workflow\"\"\"
        if workflow_id in self._workflows:
            return False
        
        self._workflows[workflow_id] = workflow
        self.logger.info(f"Workflow added: {workflow_id}")
        return True
    
    def get_steps(self, workflow_id: str) -> List[Dict]:
        \"\"\"Lấy các bước của workflow\"\"\"
        workflow = self.get_workflow(workflow_id)
        return workflow.get('steps', []) if workflow else []
    
    def get_current_step(self, workflow_id: str, current_status: str) -> Optional[Dict]:
        \"\"\"Lấy bước hiện tại\"\"\"
        steps = self.get_steps(workflow_id)
        for step in steps:
            if step.get('name') == current_status:
                return step
        return None
    
    def get_next_step(self, workflow_id: str, current_status: str) -> Optional[Dict]:
        \"\"\"Lấy bước tiếp theo\"\"\"
        steps = self.get_steps(workflow_id)
        for i, step in enumerate(steps):
            if step.get('name') == current_status and i + 1 < len(steps):
                return steps[i + 1]
        return None
