\"\"\"
TICH HOP WFS VAO RMS
\"\"\"

from typing import Dict, Any, Optional
import logging


class RMSWithWFS:
    \"\"\"RMS tích hợp WFS\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.rms = None
        self.wfs = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo RMS với WFS\"\"\"
        try:
            from ..rms_manager import RMSManager
            from ..wfs.services.workflow_manager import WorkflowManager
            
            self.rms = RMSManager()
            self.wfs = WorkflowManager()
            
            self.rms.initialize()
            self.wfs.initialize()
            
            self._initialized = True
            self.logger.info("RMS with WFS initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize RMS with WFS: {e}")
            return False
    
    def create_report_with_workflow(self, report_data: Dict) -> Dict:
        \"\"\"Tạo báo cáo và khởi tạo workflow\"\"\"
        # Tạo report
        report = self.rms.report_manager.create_report(report_data)
        
        if 'error' in report:
            return report
        
        # Khởi tạo workflow approval
        workflow_context = {
            'report_id': report.get('id'),
            'report_name': report.get('name'),
            'report_title': report.get('title'),
            'created_by': report.get('created_by')
        }
        
        workflow = self.wfs.start_workflow(
            'report_approval_workflow', 
            workflow_context,
            report.get('created_by')
        )
        
        return {
            'report': report,
            'workflow': workflow
        }
    
    def approve_report(self, report_id: str, approver: str, comment: str = None) -> Dict:
        \"\"\"Phê duyệt báo cáo\"\"\"
        return self.wfs.approve_report(report_id, approver, comment)
    
    def reject_report(self, report_id: str, approver: str, comment: str) -> Dict:
        \"\"\"Từ chối báo cáo\"\"\"
        return self.wfs.reject_report(report_id, approver, comment)
    
    def get_report_status(self, report_id: str) -> Dict:
        \"\"\"Lấy trạng thái báo cáo\"\"\"
        report = self.rms.report_manager.get_report(report_id)
        if not report:
            return {'error': 'Report not found'}
        
        # Tìm workflow instance
        instances = self.wfs.engine._instances
        workflow_instance = None
        
        for instance in instances.values():
            if instance.get('entity_id') == report_id:
                workflow_instance = instance
                break
        
        return {
            'report': report,
            'workflow': workflow_instance,
            'tasks': self.wfs.get_tasks(workflow_instance['id']) if workflow_instance else []
        }
    
    def get_workflow_statistics(self) -> Dict:
        \"\"\"Lấy thống kê workflow\"\"\"
        return self.wfs.get_statistics()
    
    def get_all_stats(self) -> Dict:
        \"\"\"Lấy tất cả thống kê\"\"\"
        return {
            'rms': self.rms.get_statistics(),
            'wfs': self.wfs.get_statistics()
        }
