\"\"\"
REPORT GENERATOR - Tao bao cao
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class ReportGenerator:
    \"\"\"Tạo báo cáo\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._templates = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_templates()
        self._initialized = True
        self.logger.info("ReportGenerator initialized")
        return True
    
    def _load_templates(self):
        \"\"\"Tải templates\"\"\"
        self._templates = {
            'daily': {
                'title': 'Daily Report',
                'sections': ['executive_summary', 'key_metrics', 'top_performers', 'issues']
            },
            'weekly': {
                'title': 'Weekly Report',
                'sections': ['executive_summary', 'key_metrics', 'trends', 'forecast', 'recommendations']
            },
            'monthly': {
                'title': 'Monthly Report',
                'sections': ['executive_summary', 'key_metrics', 'trends', 'comparison', 'forecast', 'strategic_recommendations']
            },
            'quarterly': {
                'title': 'Quarterly Report',
                'sections': ['executive_summary', 'key_metrics', 'trends', 'comparison', 'forecast', 'strategic_recommendations', 'financial_review']
            }
        }
    
    def generate_report(self, report_type: str, data: Dict) -> Dict:
        \"\"\"Tạo báo cáo\"\"\"
        if report_type not in self._templates:
            return {'error': 'Report type not found'}
        
        template = self._templates[report_type]
        
        report = {
            'title': template['title'],
            'type': report_type,
            'generated_at': datetime.now().isoformat(),
            'sections': self._build_sections(template['sections'], data),
            'summary': self._build_summary(data)
        }
        
        return report
    
    def _build_sections(self, section_names: List[str], data: Dict) -> List[Dict]:
        \"\"\"Xây dựng sections\"\"\"
        sections = []
        for name in section_names:
            section_data = data.get(name, {})
            sections.append({
                'name': name,
                'data': section_data
            })
        return sections
    
    def _build_summary(self, data: Dict) -> Dict:
        \"\"\"Xây dựng tóm tắt\"\"\"
        return {
            'total_revenue': data.get('revenue', 0),
            'total_users': data.get('users', 0),
            'key_insights': data.get('insights', []),
            'recommendations': data.get('recommendations', [])
        }
    
    def export_report(self, report: Dict, format: str = "json") -> str:
        \"\"\"Xuất báo cáo\"\"\"
        import json
        
        if format == "json":
            return json.dumps(report, ensure_ascii=False, indent=2)
        elif format == "html":
            return self._to_html(report)
        else:
            return str(report)
    
    def _to_html(self, report: Dict) -> str:
        \"\"\"Chuyển sang HTML\"\"\"
        return f\"\"\"
        <html>
        <head><title>{report.get('title', 'Report')}</title></head>
        <body>
            <h1>{report.get('title', 'Report')}</h1>
            <p>Generated: {report.get('generated_at')}</p>
            <h2>Summary</h2>
            <ul>
                <li>Revenue: {report.get('summary', {}).get('total_revenue', 0)}</li>
                <li>Users: {report.get('summary', {}).get('total_users', 0)}</li>
            </ul>
            <h2>Sections</h2>
            {''.join(f'<h3>{s.get("name")}</h3><pre>{s.get("data")}</pre>' for s in report.get('sections', []))}
        </body>
        </html>
        \"\"\"
    
    def get_templates(self) -> List[str]:
        \"\"\"Lấy danh sách templates\"\"\"
        return list(self._templates.keys())
