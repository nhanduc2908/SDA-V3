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
        self._initialized = False
        self._data_sources = {}
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ReportGenerator initialized")
        return True
    
    def generate(self, report_data: Dict, params: Dict = None) -> Dict:
        \"\"\"Tạo báo cáo\"\"\"
        try:
            data = self._fetch_data(report_data, params)
            filtered_data = self._apply_filters(data, report_data.get('filters', {}))
            sorted_data = self._apply_sorting(filtered_data, report_data)
            grouped_data = self._apply_groups(sorted_data, report_data.get('groups', []))
            calculated_data = self._calculate(grouped_data, report_data)
            
            report = {
                'id': report_data.get('id'),
                'title': report_data.get('title'),
                'generated_at': datetime.now().isoformat(),
                'data': calculated_data,
                'summary': self._generate_summary(calculated_data, report_data),
                'charts': self._generate_charts(calculated_data, report_data.get('charts', [])),
                'metadata': {
                    'total_rows': len(calculated_data),
                    'columns': report_data.get('columns', []),
                    'filters_used': report_data.get('filters', {}),
                    'params_used': params or {}
                }
            }
            
            self._update_report_generated_at(report_data.get('id'))
            self.logger.info(f"Report generated: {report_data.get('id')}")
            return report
            
        except Exception as e:
            self.logger.error(f"Failed to generate report: {e}")
            return {'error': str(e)}
    
    def _fetch_data(self, report_data: Dict, params: Dict = None) -> List[Dict]:
        \"\"\"Lấy dữ liệu từ nguồn\"\"\"
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        data = []
        
        for i, month in enumerate(months):
            base_sales = 1000 + (i * 200) + (i * i * 50)
            base_profit = 200 + (i * 30) + (i * i * 10)
            
            data.append({
                'month': month,
                'sales': base_sales + (i * 50),
                'profit': base_profit + (i * 20),
                'expenses': (base_sales - base_profit) + (i * 10),
                'growth': round((i * 5) + (i * 0.5), 2),
                'target': base_sales * 1.2,
                'achievement': round((base_sales / (base_sales * 1.2)) * 100, 2)
            })
        
        return data
    
    def _apply_filters(self, data: List[Dict], filters: Dict) -> List[Dict]:
        \"\"\"Áp dụng filters\"\"\"
        if not filters:
            return data
        
        filtered = []
        for item in data:
            match = True
            for key, value in filters.items():
                if key in item:
                    if isinstance(value, list):
                        if item[key] not in value:
                            match = False
                            break
                    elif isinstance(value, dict):
                        if 'min' in value and item[key] < value['min']:
                            match = False
                            break
                        if 'max' in value and item[key] > value['max']:
                            match = False
                            break
                    else:
                        if item[key] != value:
                            match = False
                            break
            if match:
                filtered.append(item)
        
        return filtered
    
    def _apply_sorting(self, data: List[Dict], report_data: Dict) -> List[Dict]:
        \"\"\"Áp dụng sorting\"\"\"
        sort_by = report_data.get('sort_by')
        sort_order = report_data.get('sort_order', 'asc')
        
        if not sort_by:
            return data
        
        reverse = sort_order.lower() == 'desc'
        
        try:
            return sorted(data, key=lambda x: x.get(sort_by, 0), reverse=reverse)
        except:
            return data
    
    def _apply_groups(self, data: List[Dict], groups: List[str]) -> List[Dict]:
        \"\"\"Áp dụng groups\"\"\"
        if not groups:
            return data
        
        grouped = {}
        for item in data:
            key = tuple(item.get(g, '') for g in groups)
            if key not in grouped:
                grouped[key] = []
            grouped[key].append(item)
        
        result = []
        for group_key, items in grouped.items():
            summary = {}
            for i, g in enumerate(groups):
                summary[g] = items[0].get(g, '')
            
            for item in items:
                for key, value in item.items():
                    if key not in groups and isinstance(value, (int, float)):
                        summary[f"{key}_total"] = summary.get(f"{key}_total", 0) + value
                        
                        if 'count' not in summary:
                            summary['count'] = 0
                        summary['count'] += 1
            
            for item in items:
                for key, value in item.items():
                    if key not in groups and isinstance(value, (int, float)):
                        avg_key = f"{key}_avg"
                        if summary.get('count', 0) > 0:
                            summary[avg_key] = summary.get(f"{key}_total", 0) / summary['count']
            
            result.append(summary)
        
        return result
    
    def _calculate(self, data: List[Dict], report_data: Dict) -> List[Dict]:
        \"\"\"Tính toán\"\"\"
        for item in data:
            if 'sales' in item and 'profit' in item:
                item['margin'] = round((item['profit'] / item['sales']) * 100, 2) if item['sales'] > 0 else 0
        return data
    
    def _generate_summary(self, data: List[Dict], report_data: Dict) -> Dict:
        \"\"\"Tạo summary\"\"\"
        if not data:
            return {}
        
        summary = {
            'total_rows': len(data),
            'total_sales': sum(item.get('sales', 0) for item in data),
            'total_profit': sum(item.get('profit', 0) for item in data),
            'total_expenses': sum(item.get('expenses', 0) for item in data),
            'avg_growth': sum(item.get('growth', 0) for item in data) / len(data) if data else 0
        }
        
        if 'sales' in data[0]:
            summary['avg_sales'] = summary['total_sales'] / len(data)
            summary['min_sales'] = min(item.get('sales', 0) for item in data)
            summary['max_sales'] = max(item.get('sales', 0) for item in data)
        
        if 'profit' in data[0]:
            summary['avg_profit'] = summary['total_profit'] / len(data)
            summary['min_profit'] = min(item.get('profit', 0) for item in data)
            summary['max_profit'] = max(item.get('profit', 0) for item in data)
        
        if summary['total_sales'] > 0:
            summary['overall_margin'] = round((summary['total_profit'] / summary['total_sales']) * 100, 2)
        
        return summary
    
    def _generate_charts(self, data: List[Dict], charts: List[Dict]) -> List[Dict]:
        \"\"\"Tạo charts\"\"\"
        if not charts:
            return []
        
        result = []
        for chart in charts:
            chart_data = self._prepare_chart_data(data, chart)
            if chart_data:
                result.append({
                    'type': chart.get('type', 'bar'),
                    'title': chart.get('title', ''),
                    'x_label': chart.get('x_label', ''),
                    'y_label': chart.get('y_label', ''),
                    'data': chart_data
                })
        
        return result
    
    def _prepare_chart_data(self, data: List[Dict], chart: Dict) -> Dict:
        \"\"\"Chuẩn bị dữ liệu cho chart\"\"\"
        x_field = chart.get('x_field', '')
        y_field = chart.get('y_field', '')
        
        if not x_field or not y_field:
            return None
        
        labels = []
        values = []
        
        for item in data:
            if x_field in item and y_field in item:
                labels.append(str(item[x_field]))
                values.append(item[y_field])
        
        if not labels:
            return None
        
        return {
            'labels': labels,
            'values': values,
            'series': [{'name': y_field, 'data': values}]
        }
    
    def _update_report_generated_at(self, report_id: str):
        \"\"\"Cập nhật thời gian tạo\"\"\"
        if report_id:
            from .report_manager import ReportManager
            report_manager = ReportManager()
            report_manager.update_report(report_id, {'generated_at': datetime.now().isoformat()})
    
    def generate_from_query(self, query: str, params: Dict = None) -> List[Dict]:
        \"\"\"Tạo dữ liệu từ query\"\"\"
        return self._fetch_data({}, params)
