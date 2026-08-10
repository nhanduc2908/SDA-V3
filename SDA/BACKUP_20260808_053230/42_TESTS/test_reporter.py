\"\"\"
TEST REPORTER - Bao cao test
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json
from datetime import datetime


class TestReporter:
    \"\"\"Tạo báo cáo test\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TestReporter initialized")
        return True
    
    def generate_report(self, results: Dict) -> Dict:
        \"\"\"Tạo báo cáo\"\"\"
        report = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'total': results.get('total', 0),
                'passed': results.get('passed', 0),
                'failed': results.get('failed', 0),
                'skipped': results.get('skipped', 0),
                'pass_rate': (results.get('passed', 0) / results.get('total', 1)) * 100
            },
            'details': results.get('results', []),
            'duration': self._calculate_duration(results.get('results', []))
        }
        
        return report
    
    def _calculate_duration(self, results: List[Dict]) -> float:
        \"\"\"Tính tổng thời gian\"\"\"
        return sum(r.get('duration', 0) for r in results)
    
    def export_json(self, report: Dict, file_path: str) -> bool:
        \"\"\"Xuất báo cáo JSON\"\"\"
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
            self.logger.info(f"Report exported to JSON: {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to export JSON: {e}")
            return False
    
    def export_html(self, report: Dict, file_path: str) -> bool:
        \"\"\"Xuất báo cáo HTML\"\"\"
        try:
            html = self._generate_html(report)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html)
            self.logger.info(f"Report exported to HTML: {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to export HTML: {e}")
            return False
    
    def export_xml(self, report: Dict, file_path: str) -> bool:
        \"\"\"Xuất báo cáo XML\"\"\"
        try:
            xml = self._generate_xml(report)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(xml)
            self.logger.info(f"Report exported to XML: {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to export XML: {e}")
            return False
    
    def _generate_html(self, report: Dict) -> str:
        \"\"\"Tạo HTML report\"\"\"
        summary = report.get('summary', {})
        details = report.get('details', [])
        
        rows = ''
        for detail in details:
            status_color = 'green' if detail.get('status') == 'passed' else 'red'
            rows += f"""
            <tr>
                <td>{detail.get('test_name', '')}</td>
                <td>{detail.get('type', '')}</td>
                <td style="color: {status_color}">{detail.get('status', '')}</td>
                <td>{detail.get('duration', 0):.3f}s</td>
                <td>{len(detail.get('assertions', []))}</td>
            </tr>
            """
        
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Test Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                h1 {{ color: #333; }}
                .summary {{ background: #f5f5f5; padding: 15px; border-radius: 5px; }}
                .passed {{ color: green; }}
                .failed {{ color: red; }}
                table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background: #4CAF50; color: white; }}
                tr:nth-child(even) {{ background: #f2f2f2; }}
            </style>
        </head>
        <body>
            <h1>Test Report</h1>
            <p>Generated: {report.get('timestamp')}</p>
            <div class="summary">
                <h2>Summary</h2>
                <p>Total: {summary.get('total', 0)}</p>
                <p class="passed">Passed: {summary.get('passed', 0)}</p>
                <p class="failed">Failed: {summary.get('failed', 0)}</p>
                <p>Skipped: {summary.get('skipped', 0)}</p>
                <p>Pass Rate: {summary.get('pass_rate', 0):.1f}%</p>
                <p>Duration: {report.get('duration', 0):.3f}s</p>
            </div>
            <h2>Details</h2>
            <table>
                <tr>
                    <th>Test Name</th>
                    <th>Type</th>
                    <th>Status</th>
                    <th>Duration</th>
                    <th>Assertions</th>
                </tr>
                {rows}
            </table>
        </body>
        </html>
        """
    
    def _generate_xml(self, report: Dict) -> str:
        \"\"\"Tạo XML report\"\"\"
        summary = report.get('summary', {})
        details = report.get('details', [])
        
        rows = ''
        for detail in details:
            rows += f"""
            <testcase name="{detail.get('test_name', '')}" 
                     type="{detail.get('type', '')}" 
                     status="{detail.get('status', '')}" 
                     duration="{detail.get('duration', 0)}">
            </testcase>
            """
        
        return f"""<?xml version="1.0" encoding="UTF-8"?>
        <testsuite>
            <summary>
                <total>{summary.get('total', 0)}</total>
                <passed>{summary.get('passed', 0)}</passed>
                <failed>{summary.get('failed', 0)}</failed>
                <skipped>{summary.get('skipped', 0)}</skipped>
                <pass_rate>{summary.get('pass_rate', 0)}</pass_rate>
                <duration>{report.get('duration', 0)}</duration>
                <timestamp>{report.get('timestamp')}</timestamp>
            </summary>
            <details>
                {rows}
            </details>
        </testsuite>
        """
    
    def get_supported_formats(self) -> List[str]:
        \"\"\"Lấy danh sách định dạng\"\"\"
        return ['json', 'html', 'xml']
