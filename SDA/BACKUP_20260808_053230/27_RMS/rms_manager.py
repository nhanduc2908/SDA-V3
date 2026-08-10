\"\"\"
RMS MANAGER - Quan ly RMS chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json
import os


class RMSManager:
    \"\"\"Quản lý RMS tập trung\"\"\"
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = False
        self._reports = {}
        self._templates = {}
        self._exports = {}
        self._schedules = {}
        self.logger = logging.getLogger(__name__)
        self._config = {}
        
        # Load configuration
        self._load_config()
    
    def _load_config(self):
        \"\"\"Load configuration\"\"\"
        self._config = {
            'storage_path': 'exports/',
            'template_path': 'templates/',
            'max_export_size': 100 * 1024 * 1024,
            'supported_formats': ['pdf', 'excel', 'csv', 'html', 'json'],
            'default_format': 'pdf',
            'default_template': 'default'
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo RMS Manager\"\"\"
        try:
            from .report_manager import ReportManager
            from .report_generator import ReportGenerator
            from .report_exporter import ReportExporter
            from .report_scheduler import ReportScheduler
            from .report_template import ReportTemplate
            
            self.report_manager = ReportManager()
            self.report_generator = ReportGenerator()
            self.report_exporter = ReportExporter()
            self.report_scheduler = ReportScheduler()
            self.report_template = ReportTemplate()
            
            # Initialize components
            self.report_manager.initialize()
            self.report_generator.initialize()
            self.report_exporter.initialize()
            self.report_scheduler.initialize()
            self.report_template.initialize()
            
            # Create default templates
            self.report_template.create_builtin_templates()
            
            # Load default reports
            self._load_default_data()
            
            self._initialized = True
            self.logger.info("RMS Manager initialized successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize RMS Manager: {e}")
            return False
    
    def _load_default_data(self):
        \"\"\"Load default data\"\"\"
        sample_report = {
            'name': 'Monthly Sales Report',
            'title': 'Monthly Sales Performance',
            'category': 'sales',
            'data_source': 'sales_db',
            'created_by': 'system',
            'columns': [
                {'field': 'month', 'label': 'Month', 'type': 'string'},
                {'field': 'sales', 'label': 'Sales', 'type': 'number'},
                {'field': 'profit', 'label': 'Profit', 'type': 'number'}
            ]
        }
        self.report_manager.create_report(sample_report)
    
    def get_reports(self, category: str = None, status: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách báo cáo\"\"\"
        reports = self.report_manager.get_all_reports()
        
        if category:
            reports = [r for r in reports if r.get('category') == category]
        
        if status:
            reports = [r for r in reports if r.get('status') == status]
        
        return reports
    
    def get_templates(self) -> List[Dict]:
        \"\"\"Lấy danh sách templates\"\"\"
        return self.report_template.list_templates()
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        reports = self.report_manager.get_all_reports()
        templates = self.report_template.list_templates()
        
        return {
            'total_reports': len(reports),
            'total_templates': len(templates),
            'scheduled_reports': len([r for r in reports if r.get('is_scheduled')]),
            'active_reports': len([r for r in reports if r.get('is_active')]),
            'generated_reports': len([r for r in reports if r.get('generated_at')]),
            'total_views': sum(r.get('view_count', 0) for r in reports),
            'total_downloads': sum(r.get('download_count', 0) for r in reports)
        }
    
    def health_check(self) -> Dict[str, Any]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'components': {
                'report_manager': hasattr(self, 'report_manager'),
                'report_generator': hasattr(self, 'report_generator'),
                'report_exporter': hasattr(self, 'report_exporter'),
                'report_scheduler': hasattr(self, 'report_scheduler'),
                'report_template': hasattr(self, 'report_template')
            },
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_report(self, report_id: str, params: Dict = None) -> Dict:
        \"\"\"Tạo báo cáo\"\"\"
        report = self.report_manager.get_report(report_id)
        if not report:
            return {'error': 'Report not found'}
        
        return self.report_generator.generate(report, params)
    
    def export_report(self, report_id: str, format: str = "pdf", options: Dict = None) -> Dict:
        \"\"\"Xuất báo cáo\"\"\"
        report = self.report_manager.get_report(report_id)
        if not report:
            return {'error': 'Report not found'}
        
        generated = self.generate_report(report_id)
        if 'error' in generated:
            return generated
        
        return self.report_exporter.export(generated, format, options)
    
    def schedule_report(self, report_id: str, cron: str, recipients: List[str] = None) -> Dict:
        \"\"\"Lên lịch báo cáo\"\"\"
        report = self.report_manager.get_report(report_id)
        if not report:
            return {'error': 'Report not found'}
        
        if recipients:
            self.report_manager.update_report(report_id, {'recipients': recipients})
        
        success = self.report_scheduler.schedule_report(report_id, cron)
        if success:
            self.report_manager.update_report(report_id, {
                'is_scheduled': True,
                'schedule': cron
            })
            return {'success': True, 'report_id': report_id}
        else:
            return {'error': 'Invalid cron expression'}
    
    def get_system_info(self) -> Dict:
        \"\"\"Lấy thông tin hệ thống\"\"\"
        import sys
        import platform
        
        return {
            'version': '2.0.0',
            'python_version': sys.version,
            'platform': platform.platform(),
            'reports_count': len(self._reports),
            'templates_count': len(self._templates),
            'exports_count': len(self._exports),
            'schedules_count': len(self._schedules),
            'initialized': self._initialized
        }
