\"\"\"
REPORT MANAGER - Quan ly bao cao
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
import json
import os


class ReportManager:
    \"\"\"Quản lý báo cáo\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._reports = {}
        self._initialized = False
        self._storage_file = "reports.json"
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            self._load_reports()
            self._initialized = True
            self.logger.info("ReportManager initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize ReportManager: {e}")
            return False
    
    def _load_reports(self):
        \"\"\"Load reports from storage\"\"\"
        if os.path.exists(self._storage_file):
            try:
                with open(self._storage_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._reports = data.get('reports', {})
            except:
                self._reports = {}
    
    def _save_reports(self):
        \"\"\"Save reports to storage\"\"\"
        try:
            with open(self._storage_file, 'w', encoding='utf-8') as f:
                json.dump({'reports': self._reports}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to save reports: {e}")
    
    def create_report(self, data: Dict) -> Dict:
        \"\"\"Tạo báo cáo mới\"\"\"
        from .models.report import Report
        
        report_id = data.get('id') or str(uuid.uuid4())[:8]
        
        try:
            report = Report(
                id=report_id,
                name=data.get('name', 'New Report'),
                title=data.get('title', 'New Report'),
                description=data.get('description'),
                category=data.get('category', 'general'),
                config=data.get('config', {}),
                filters=data.get('filters', {}),
                columns=data.get('columns', []),
                groups=data.get('groups', []),
                data_source=data.get('data_source', ''),
                query=data.get('query'),
                template_id=data.get('template_id'),
                created_by=data.get('created_by', 'system'),
                is_scheduled=data.get('is_scheduled', False),
                schedule=data.get('schedule'),
                recipients=data.get('recipients', []),
                tags=data.get('tags', [])
            )
            
            self._reports[report_id] = report.dict()
            self._save_reports()
            
            self.logger.info(f"Report created: {report_id}")
            return report.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to create report: {e}")
            return {'error': str(e)}
    
    def get_report(self, report_id: str) -> Optional[Dict]:
        \"\"\"Lấy báo cáo\"\"\"
        report = self._reports.get(report_id)
        if report:
            report['view_count'] = report.get('view_count', 0) + 1
            self._save_reports()
        return report
    
    def get_all_reports(self) -> List[Dict]:
        \"\"\"Lấy tất cả báo cáo\"\"\"
        return list(self._reports.values())
    
    def update_report(self, report_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật báo cáo\"\"\"
        if report_id not in self._reports:
            return None
        
        report = self._reports[report_id]
        
        for key, value in data.items():
            if key in report:
                report[key] = value
        
        report['updated_at'] = datetime.now().isoformat()
        report['version'] = report.get('version', 0) + 1
        
        self._save_reports()
        self.logger.info(f"Report updated: {report_id}")
        return report
    
    def delete_report(self, report_id: str) -> bool:
        \"\"\"Xóa báo cáo\"\"\"
        if report_id in self._reports:
            del self._reports[report_id]
            self._save_reports()
            self.logger.info(f"Report deleted: {report_id}")
            return True
        return False
    
    def get_reports_by_category(self, category: str) -> List[Dict]:
        \"\"\"Lấy báo cáo theo category\"\"\"
        return [r for r in self._reports.values() if r.get('category') == category]
    
    def get_reports_by_status(self, status: str) -> List[Dict]:
        \"\"\"Lấy báo cáo theo status\"\"\"
        return [r for r in self._reports.values() if r.get('status') == status]
    
    def get_scheduled_reports(self) -> List[Dict]:
        \"\"\"Lấy báo cáo có lịch\"\"\"
        return [r for r in self._reports.values() if r.get('is_scheduled')]
    
    def search_reports(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm báo cáo\"\"\"
        results = []
        query = query.lower()
        
        for report in self._reports.values():
            if (query in report.get('name', '').lower() or 
                query in report.get('title', '').lower() or 
                query in report.get('description', '').lower() or
                any(query in tag.lower() for tag in report.get('tags', []))):
                results.append(report)
        
        return results
    
    def get_report_statistics(self) -> Dict:
        \"\"\"Lấy thống kê báo cáo\"\"\"
        reports = self._reports.values()
        
        return {
            'total': len(reports),
            'by_category': self._count_by_field('category'),
            'by_status': self._count_by_field('status'),
            'scheduled': len([r for r in reports if r.get('is_scheduled')]),
            'active': len([r for r in reports if r.get('is_active')]),
            'total_views': sum(r.get('view_count', 0) for r in reports),
            'total_downloads': sum(r.get('download_count', 0) for r in reports)
        }
    
    def _count_by_field(self, field: str) -> Dict:
        \"\"\"Đếm theo field\"\"\"
        counts = {}
        for report in self._reports.values():
            value = report.get(field, 'unknown')
            counts[value] = counts.get(value, 0) + 1
        return counts
    
    def duplicate_report(self, report_id: str, new_name: str) -> Optional[Dict]:
        \"\"\"Nhân bản báo cáo\"\"\"
        report = self.get_report(report_id)
        if not report:
            return None
        
        new_report = report.copy()
        new_report['id'] = str(uuid.uuid4())[:8]
        new_report['name'] = new_name
        new_report['title'] = f"{report.get('title')} (Copy)"
        new_report['created_at'] = datetime.now().isoformat()
        new_report['updated_at'] = datetime.now().isoformat()
        new_report['view_count'] = 0
        new_report['download_count'] = 0
        new_report['version'] = 1
        
        self._reports[new_report['id']] = new_report
        self._save_reports()
        
        return new_report
