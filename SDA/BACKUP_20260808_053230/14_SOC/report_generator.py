\"\"\"
REPORT GENERATOR - Tao bao cao
\"\"\"

from typing import Dict, Any, List
from datetime import datetime
import json


class ReportGenerator:
    \"\"\"Tạo báo cáo bảo mật\"\"\"
    
    def __init__(self, soc_manager):
        self.soc_manager = soc_manager
    
    def generate_security_report(self, report_type: str = "daily") -> Dict[str, Any]:
        \"\"\"Tạo báo cáo bảo mật\"\"\"
        stats = self.soc_manager.get_statistics()
        
        return {
            'title': f'Báo cáo bảo mật {report_type}',
            'generated_at': datetime.now().isoformat(),
            'type': report_type,
            'summary': {
                'total_incidents': stats.get('total_incidents', 0),
                'total_alerts': stats.get('total_alerts', 0),
                'total_threats': stats.get('total_threats', 0),
                'critical_incidents': stats.get('incidents_by_severity', {}).get('critical', 0),
                'high_alerts': stats.get('alerts_by_severity', {}).get('high', 0)
            },
            'details': {
                'incidents': self.soc_manager.get_incidents()[:20],
                'alerts': self.soc_manager.get_alerts()[:20]
            },
            'recommendations': [
                'Cập nhật hệ thống định kỳ',
                'Tăng cường giám sát',
                'Đào tạo nhân viên về bảo mật',
                'Kiểm tra và đánh giá lỗ hổng'
            ]
        }
    
    def export_report(self, report: Dict[str, Any], format: str = "json") -> str:
        \"\"\"Xuất báo cáo\"\"\"
        if format == "json":
            return json.dumps(report, indent=2, ensure_ascii=False)
        elif format == "html":
            return self._to_html(report)
        return str(report)
    
    def _to_html(self, report: Dict) -> str:
        \"\"\"Chuyển sang HTML\"\"\"
        return f\"\"\"
        <html>
        <head><title>{report.get('title', 'Security Report')}</title></head>
        <body>
            <h1>{report.get('title', 'Security Report')}</h1>
            <p>Generated: {report.get('generated_at')}</p>
            <h2>Summary</h2>
            <pre>{json.dumps(report.get('summary', {}), indent=2)}</pre>
            <h2>Recommendations</h2>
            <ul>
                {''.join(f'<li>{r}</li>' for r in report.get('recommendations', []))}
            </ul>
        </body>
        </html>
        \"\"\"
