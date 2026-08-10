\"\"\"
REPORT SCHEDULER - Len lich bao cao
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import threading
import time
from datetime import datetime
import croniter


class ReportScheduler:
    \"\"\"Lên lịch báo cáo\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._schedules = {}
        self._running = False
        self._thread = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ReportScheduler initialized")
        return True
    
    def schedule_report(self, report_id: str, cron_expression: str) -> bool:
        \"\"\"Lên lịch báo cáo\"\"\"
        if not croniter.croniter.is_valid(cron_expression):
            return False
        
        self._schedules[report_id] = {
            'report_id': report_id,
            'cron': cron_expression,
            'next_run': self._get_next_run(cron_expression),
            'last_run': None,
            'status': 'active'
        }
        
        self.logger.info(f"Report scheduled: {report_id} -> {cron_expression}")
        return True
    
    def _get_next_run(self, cron_expression: str) -> datetime:
        \"\"\"Lấy thời gian chạy tiếp theo\"\"\"
        cron = croniter.croniter(cron_expression, datetime.now())
        return cron.get_next(datetime)
    
    def remove_schedule(self, report_id: str) -> bool:
        \"\"\"Xóa lịch\"\"\"
        if report_id in self._schedules:
            del self._schedules[report_id]
            self.logger.info(f"Schedule removed: {report_id}")
            return True
        return False
    
    def start(self):
        \"\"\"Bắt đầu scheduler\"\"\"
        if self._running:
            return
        
        self._running = True
        self._thread = threading.Thread(target=self._run_scheduler)
        self._thread.daemon = True
        self._thread.start()
        self.logger.info("ReportScheduler started")
    
    def stop(self):
        \"\"\"Dừng scheduler\"\"\"
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self.logger.info("ReportScheduler stopped")
    
    def _run_scheduler(self):
        \"\"\"Vòng lặp scheduler\"\"\"
        while self._running:
            now = datetime.now()
            
            for report_id, schedule in self._schedules.items():
                if schedule['status'] != 'active':
                    continue
                
                if schedule['next_run'] <= now:
                    self._execute_report(report_id)
                    
                    cron = croniter.croniter(schedule['cron'], now)
                    schedule['next_run'] = cron.get_next(datetime)
                    schedule['last_run'] = now
            
            time.sleep(60)
    
    def _execute_report(self, report_id: str):
        \"\"\"Thực thi báo cáo\"\"\"
        self.logger.info(f"Executing scheduled report: {report_id}")
        
        from .report_generator import ReportGenerator
        from .report_exporter import ReportExporter
        from .report_manager import ReportManager
        
        report_manager = ReportManager()
        report = report_manager.get_report(report_id)
        
        if not report:
            self.logger.error(f"Report not found: {report_id}")
            return
        
        generator = ReportGenerator()
        generated = generator.generate(report)
        
        exporter = ReportExporter()
        exported = exporter.export(generated, 'pdf')
        
        self._send_report(report, exported)
    
    def _send_report(self, report: Dict, exported: Dict):
        \"\"\"Gửi báo cáo\"\"\"
        recipients = report.get('recipients', [])
        if not recipients:
            return
        
        self.logger.info(f"Sending report to: {', '.join(recipients)}")
    
    def get_schedules(self) -> Dict:
        \"\"\"Lấy danh sách schedules\"\"\"
        return self._schedules
    
    def get_status(self) -> Dict:
        \"\"\"Lấy trạng thái\"\"\"
        return {
            'running': self._running,
            'schedules_count': len(self._schedules),
            'active_schedules': len([s for s in self._schedules.values() if s['status'] == 'active'])
        }
