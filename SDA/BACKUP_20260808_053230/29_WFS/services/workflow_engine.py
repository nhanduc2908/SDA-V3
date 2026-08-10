\"\"\"
WORKFLOW ENGINE - Dong co quy trinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json


class WorkflowEngine:
    \"\"\"Engine xử lý workflow\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._definitions = {}
        self._instances = {}
        self._tasks = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo workflow engine\"\"\"
        try:
            self._initialized = True
            self.logger.info("WorkflowEngine initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize WorkflowEngine: {e}")
            return False
    
    def start_workflow(self, definition_id: str, context: Dict, created_by: str) -> Dict:
        \"\"\"Khởi tạo workflow mới\"\"\"
        try:
            definition = self._definitions.get(definition_id)
            if not definition:
                return {'error': 'Workflow definition not found'}
            
            # Tạo instance
            from .models.workflow_instance import WorkflowInstance
            
            instance = WorkflowInstance(
                workflow_id=definition_id,
                workflow_name=definition.get('name', ''),
                context=context,
                status='running',
                current_step=definition.get('steps', [{}])[0].get('id', ''),
                created_by=created_by,
                started_at=datetime.now()
            )
            
            self._instances[instance.id] = instance.dict()
            
            # Tạo task đầu tiên
            self._create_next_task(instance.id)
            
            self.logger.info(f"Workflow started: {instance.id}")
            return instance.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to start workflow: {e}")
            return {'error': str(e)}
    
    def _create_next_task(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Tạo task tiếp theo\"\"\"
        instance = self._instances.get(instance_id)
        if not instance:
            return None
        
        from .models.workflow_task import WorkflowTask
        
        task = WorkflowTask(
            workflow_instance_id=instance_id,
            step_id=instance['current_step'],
            step_name=instance['current_step'],
            title=f"Task: {instance['current_step']}",
            status='pending',
            created_by=instance['created_by']
        )
        
        self._tasks[task.id] = task.dict()
        return task.dict()
    
    def complete_task(self, task_id: str, action: str, comment: str = None) -> Dict:
        \"\"\"Hoàn thành task\"\"\"
        task = self._tasks.get(task_id)
        if not task:
            return {'error': 'Task not found'}
        
        # Cập nhật task
        task['status'] = 'completed'
        task['action_taken'] = action
        task['comment'] = comment
        task['completed_at'] = datetime.now().isoformat()
        
        # Cập nhật instance
        instance = self._instances.get(task['workflow_instance_id'])
        if instance:
            instance['completed_steps'].append(task['step_id'])
            instance['progress'] = self._calculate_progress(instance)
            
            # Check if completed
            if self._is_workflow_completed(instance):
                instance['status'] = 'completed'
                instance['completed_at'] = datetime.now().isoformat()
            else:
                # Chuyển sang step tiếp theo
                self._move_to_next_step(instance)
        
        self.logger.info(f"Task completed: {task_id}")
        return task
    
    def _calculate_progress(self, instance: Dict) -> int:
        \"\"\"Tính tiến độ\"\"\"
        definition = self._definitions.get(instance['workflow_id'])
        if not definition:
            return 0
        
        total_steps = len(definition.get('steps', []))
        completed = len(instance.get('completed_steps', []))
        
        return min(int((completed / total_steps) * 100), 100)
    
    def _is_workflow_completed(self, instance: Dict) -> bool:
        \"\"\"Kiểm tra workflow đã hoàn thành\"\"\"
        definition = self._definitions.get(instance['workflow_id'])
        if not definition:
            return False
        
        total_steps = len(definition.get('steps', []))
        completed = len(instance.get('completed_steps', []))
        
        return completed >= total_steps
    
    def _move_to_next_step(self, instance: Dict):
        \"\"\"Chuyển sang step tiếp theo\"\"\"
        definition = self._definitions.get(instance['workflow_id'])
        if not definition:
            return
        
        steps = definition.get('steps', [])
        current_index = next((i for i, s in enumerate(steps) if s.get('id') == instance['current_step']), -1)
        
        if current_index < len(steps) - 1:
            next_step = steps[current_index + 1]
            instance['current_step'] = next_step.get('id')
            self._create_next_task(instance['id'])
    
    def get_instance(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin workflow instance\"\"\"
        return self._instances.get(instance_id)
    
    def get_tasks(self, instance_id: str) -> List[Dict]:
        \"\"\"Lấy tasks của instance\"\"\"
        return [t for t in self._tasks.values() if t.get('workflow_instance_id') == instance_id]
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        \"\"\"Lấy task\"\"\"
        return self._tasks.get(task_id)
    
    def register_definition(self, definition: Dict) -> str:
        \"\"\"Đăng ký workflow definition\"\"\"
        from .models.workflow_definition import WorkflowDefinition
        
        wf_def = WorkflowDefinition(**definition)
        self._definitions[wf_def.id] = wf_def.dict()
        self.logger.info(f"Workflow definition registered: {wf_def.id}")
        return wf_def.id
    
    def get_definitions(self) -> List[Dict]:
        \"\"\"Lấy danh sách definitions\"\"\"
        return list(self._definitions.values())
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._instances)
        completed = len([i for i in self._instances.values() if i.get('status') == 'completed'])
        running = len([i for i in self._instances.values() if i.get('status') == 'running'])
        pending = len([i for i in self._instances.values() if i.get('status') == 'pending'])
        
        return {
            'total_instances': total,
            'completed': completed,
            'running': running,
            'pending': pending,
            'total_tasks': len(self._tasks),
            'total_definitions': len(self._definitions)
        }
