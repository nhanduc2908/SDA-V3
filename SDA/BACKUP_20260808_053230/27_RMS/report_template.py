\"\"\"
REPORT TEMPLATE - Mau bao cao
\"\"\"

from typing import Dict, Any, Optional, List
import logging
from datetime import datetime
import jinja2
import json
import os
from pathlib import Path


class ReportTemplate:
    \"\"\"Quản lý template báo cáo\"\"\"
    
    def __init__(self, template_dir: str = None):
        self.logger = logging.getLogger(__name__)
        self.template_dir = template_dir or "templates"
        self._templates = {}
        self._jinja_env = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo template manager\"\"\"
        try:
            Path(self.template_dir).mkdir(parents=True, exist_ok=True)
            
            self._jinja_env = jinja2.Environment(
                loader=jinja2.FileSystemLoader(self.template_dir),
                autoescape=True,
                trim_blocks=True,
                lstrip_blocks=True
            )
            
            self._jinja_env.filters['format_date'] = self._format_date
            self._jinja_env.filters['format_number'] = self._format_number
            self._jinja_env.filters['format_currency'] = self._format_currency
            
            self._initialized = True
            self.logger.info("ReportTemplate initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize ReportTemplate: {e}")
            return False
    
    def _format_date(self, value, format="%d/%m/%Y"):
        \"\"\"Định dạng ngày tháng\"\"\"
        if isinstance(value, str):
            try:
                value = datetime.fromisoformat(value)
            except:
                return value
        if isinstance(value, datetime):
            return value.strftime(format)
        return value
    
    def _format_number(self, value, decimals=2):
        \"\"\"Định dạng số\"\"\"
        try:
            return f"{float(value):,.{decimals}f}"
        except:
            return value
    
    def _format_currency(self, value, currency="VND"):
        \"\"\"Định dạng tiền tệ\"\"\"
        try:
            formatted = f"{float(value):,.0f}"
            return f"{formatted} {currency}"
        except:
            return value
    
    def create_template(self, name: str, content: str, overwrite: bool = False) -> bool:
        \"\"\"Tạo template mới\"\"\"
        try:
            template_path = Path(self.template_dir) / f"{name}.html"
            
            if template_path.exists() and not overwrite:
                self.logger.warning(f"Template {name} already exists")
                return False
            
            with open(template_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            self._save_template_metadata(name, {
                'name': name,
                'created_at': datetime.now().isoformat(),
                'updated_at': datetime.now().isoformat()
            })
            
            self.logger.info(f"Template created: {name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to create template {name}: {e}")
            return False
    
    def _save_template_metadata(self, name: str, metadata: Dict):
        \"\"\"Lưu metadata template\"\"\"
        metadata_path = Path(self.template_dir) / f"{name}.meta.json"
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    def get_template(self, name: str) -> Optional[str]:
        \"\"\"Lấy nội dung template\"\"\"
        try:
            template_path = Path(self.template_dir) / f"{name}.html"
            if not template_path.exists():
                self.logger.warning(f"Template {name} not found")
                return None
            
            with open(template_path, 'r', encoding='utf-8') as f:
                return f.read()
                
        except Exception as e:
            self.logger.error(f"Failed to load template {name}: {e}")
            return None
    
    def render_template(self, name: str, data: Dict) -> Optional[str]:
        \"\"\"Render template với dữ liệu\"\"\"
        try:
            template = self._jinja_env.get_template(f"{name}.html")
            return template.render(**data)
            
        except jinja2.TemplateNotFound:
            self.logger.error(f"Template {name} not found")
            return None
        except Exception as e:
            self.logger.error(f"Failed to render template {name}: {e}")
            return None
    
    def render_string(self, template_string: str, data: Dict) -> Optional[str]:
        \"\"\"Render template từ string\"\"\"
        try:
            template = self._jinja_env.from_string(template_string)
            return template.render(**data)
            
        except Exception as e:
            self.logger.error(f"Failed to render template string: {e}")
            return None
    
    def list_templates(self) -> List[Dict]:
        \"\"\"Lấy danh sách templates\"\"\"
        templates = []
        
        try:
            for file in Path(self.template_dir).glob("*.html"):
                name = file.stem
                metadata_path = Path(self.template_dir) / f"{name}.meta.json"
                
                metadata = {}
                if metadata_path.exists():
                    with open(metadata_path, 'r', encoding='utf-8') as f:
                        metadata = json.load(f)
                
                templates.append({
                    'name': name,
                    'path': str(file),
                    'size': file.stat().st_size,
                    'created_at': metadata.get('created_at'),
                    'updated_at': metadata.get('updated_at', metadata.get('created_at'))
                })
            
        except Exception as e:
            self.logger.error(f"Failed to list templates: {e}")
        
        return templates
    
    def delete_template(self, name: str) -> bool:
        \"\"\"Xóa template\"\"\"
        try:
            template_path = Path(self.template_dir) / f"{name}.html"
            if template_path.exists():
                template_path.unlink()
            
            metadata_path = Path(self.template_dir) / f"{name}.meta.json"
            if metadata_path.exists():
                metadata_path.unlink()
            
            self.logger.info(f"Template deleted: {name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to delete template {name}: {e}")
            return False
    
    def get_default_template(self) -> str:
        \"\"\"Lấy template mặc định\"\"\"
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ title|default('Report') }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; color: #333; }
        .header { border-bottom: 2px solid #2196F3; padding-bottom: 20px; margin-bottom: 20px; }
        .header h1 { color: #2196F3; margin: 0; }
        .summary { background: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 20px; }
        .summary-item { display: inline-block; margin-right: 30px; }
        .summary-item .label { font-size: 12px; color: #666; }
        .summary-item .value { font-size: 20px; font-weight: bold; color: #2196F3; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th { background: #2196F3; color: white; padding: 10px; text-align: left; }
        td { padding: 10px; border-bottom: 1px solid #ddd; }
        tr:hover { background: #f5f5f5; }
        .footer { border-top: 2px solid #ddd; padding-top: 20px; margin-top: 20px; text-align: center; font-size: 12px; color: #666; }
    </style>
</head>
<body>
    <div class="header">
        <h1>{{ title|default('Report') }}</h1>
        <div style="margin-top: 10px; font-size: 12px; color: #999;">
            Generated: {{ generated_at|default('Now') }}
        </div>
    </div>
    
    {% if summary %}
    <div class="summary">
        <h3>Summary</h3>
        {% for key, value in summary.items() %}
        <div class="summary-item">
            <div class="label">{{ key|replace('_', ' ')|title }}</div>
            <div class="value">{{ value|format_number }}</div>
        </div>
        {% endfor %}
    </div>
    {% endif %}
    
    {% if data %}
    <table>
        <thead>
            <tr>
                {% for key in data[0].keys() %}
                <th>{{ key|replace('_', ' ')|title }}</th>
                {% endfor %}
            </tr>
        </thead>
        <tbody>
            {% for row in data %}
            <tr>
                {% for value in row.values() %}
                <td>{{ value }}</td>
                {% endfor %}
            </tr>
            {% endfor %}
        </tbody>
    </table>
    {% else %}
    <p>No data available</p>
    {% endif %}
    
    <div class="footer">
        Generated by RMS System - {{ generated_at|default('Now') }}
    </div>
</body>
</html>
        """
    
    def create_default_template(self) -> bool:
        \"\"\"Tạo template mặc định\"\"\"
        return self.create_template("default", self.get_default_template(), overwrite=True)
    
    def get_builtin_templates(self) -> Dict[str, str]:
        \"\"\"Lấy danh sách template có sẵn\"\"\"
        return {
            'default': self.get_default_template(),
            'executive': self._get_executive_template(),
            'detailed': self._get_detailed_template(),
            'summary': self._get_summary_template()
        }
    
    def _get_executive_template(self) -> str:
        \"\"\"Template cho báo cáo điều hành\"\"\"
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ title|default('Executive Report') }}</title>
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; margin: 40px; color: #2c3e50; background: #ecf0f1; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 40px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        .header { border-bottom: 3px solid #2c3e50; padding-bottom: 20px; margin-bottom: 30px; }
        .header h1 { color: #2c3e50; font-size: 28px; margin: 0; }
        .kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin: 30px 0; }
        .kpi-item { background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 4px solid #3498db; }
        .kpi-item .kpi-label { font-size: 12px; color: #7f8c8d; text-transform: uppercase; }
        .kpi-item .kpi-value { font-size: 24px; font-weight: bold; color: #2c3e50; margin-top: 5px; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th { background: #34495e; color: white; padding: 12px; text-align: left; }
        td { padding: 12px; border-bottom: 1px solid #ecf0f1; }
        .footer { margin-top: 40px; padding-top: 20px; border-top: 2px solid #ecf0f1; text-align: center; font-size: 12px; color: #7f8c8d; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{ title|default('Executive Report') }}</h1>
            <div style="color: #7f8c8d; font-size: 14px; margin-top: 5px;">
                Generated: {{ generated_at|default('Now') }}
            </div>
        </div>
        
        {% if kpis %}
        <div class="kpi-grid">
            {% for kpi in kpis %}
            <div class="kpi-item">
                <div class="kpi-label">{{ kpi.label }}</div>
                <div class="kpi-value">{{ kpi.value|format_number }}</div>
            </div>
            {% endfor %}
        </div>
        {% endif %}
        
        {% if data %}
        <h3>Detailed Data</h3>
        <table>
            <thead>
                <tr>
                    {% for key in data[0].keys() %}
                    <th>{{ key|replace('_', ' ')|title }}</th>
                    {% endfor %}
                </tr>
            </thead>
            <tbody>
                {% for row in data %}
                <tr>
                    {% for value in row.values() %}
                    <td>{{ value }}</td>
                    {% endfor %}
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% endif %}
        
        <div class="footer">Confidential - Executive Use Only</div>
    </div>
</body>
</html>
        """
    
    def _get_detailed_template(self) -> str:
        \"\"\"Template cho báo cáo chi tiết\"\"\"
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ title|default('Detailed Report') }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; color: #333; }
        h1 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
        table { width: 100%; border-collapse: collapse; font-size: 14px; }
        th { background: #2c3e50; color: white; padding: 8px 12px; text-align: left; }
        td { padding: 8px 12px; border-bottom: 1px solid #ddd; }
        tr:nth-child(even) { background: #f9f9f9; }
        .footer { margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; font-size: 12px; color: #666; }
    </style>
</head>
<body>
    <h1>{{ title|default('Detailed Report') }}</h1>
    <p><strong>Generated:</strong> {{ generated_at|default('Now') }}</p>
    
    {% if data %}
    <table>
        <thead>
            <tr>
                {% for key in data[0].keys() %}
                <th>{{ key|replace('_', ' ')|title }}</th>
                {% endfor %}
            </tr>
        </thead>
        <tbody>
            {% for row in data %}
            <tr>
                {% for value in row.values() %}
                <td>{{ value }}</td>
                {% endfor %}
            </tr>
            {% endfor %}
        </tbody>
    </table>
    <p><strong>Total Records:</strong> {{ data|length }}</p>
    {% else %}
    <p>No data available</p>
    {% endif %}
    
    <div class="footer">Generated by RMS System</div>
</body>
</html>
        """
    
    def _get_summary_template(self) -> str:
        \"\"\"Template cho báo cáo tóm tắt\"\"\"
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ title|default('Summary Report') }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 30px; color: #333; }
        .header { text-align: center; border-bottom: 2px solid #2c3e50; padding-bottom: 20px; margin-bottom: 30px; }
        .header h1 { color: #2c3e50; margin: 0; }
        .summary-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin: 30px 0; }
        .summary-box { background: #f8f9fa; padding: 20px; border-radius: 8px; text-align: center; }
        .summary-box .number { font-size: 32px; font-weight: bold; color: #2c3e50; }
        .summary-box .label { font-size: 14px; color: #7f8c8d; margin-top: 5px; }
        .footer { margin-top: 40px; text-align: center; font-size: 12px; color: #7f8c8d; border-top: 1px solid #ecf0f1; padding-top: 20px; }
    </style>
</head>
<body>
    <div class="header">
        <h1>{{ title|default('Summary Report') }}</h1>
        <div style="margin-top: 10px; font-size: 12px; color: #999;">
            Generated: {{ generated_at|default('Now') }}
        </div>
    </div>
    
    {% if summary %}
    <div class="summary-grid">
        {% for key, value in summary.items() %}
        <div class="summary-box">
            <div class="number">{{ value|format_number }}</div>
            <div class="label">{{ key|replace('_', ' ')|title }}</div>
        </div>
        {% endfor %}
    </div>
    {% endif %}
    
    <div class="footer">RMS System - Summary Report</div>
</body>
</html>
        """
    
    def create_builtin_templates(self) -> int:
        \"\"\"Tạo tất cả template có sẵn\"\"\"
        count = 0
        for name, content in self.get_builtin_templates().items():
            if self.create_template(name, content, overwrite=True):
                count += 1
        return count
    
    def get_template_info(self, name: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin template\"\"\"
        try:
            metadata_path = Path(self.template_dir) / f"{name}.meta.json"
            if not metadata_path.exists():
                return None
            
            with open(metadata_path, 'r', encoding='utf-8') as f:
                return json.load(f)
                
        except Exception as e:
            self.logger.error(f"Failed to get template info {name}: {e}")
            return None
    
    def update_template(self, name: str, content: str) -> bool:
        \"\"\"Cập nhật template\"\"\"
        try:
            template_path = Path(self.template_dir) / f"{name}.html"
            if not template_path.exists():
                self.logger.warning(f"Template {name} not found")
                return False
            
            with open(template_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            metadata = self.get_template_info(name) or {}
            metadata['updated_at'] = datetime.now().isoformat()
            self._save_template_metadata(name, metadata)
            
            self.logger.info(f"Template updated: {name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to update template {name}: {e}")
            return False
    
    def duplicate_template(self, name: str, new_name: str) -> bool:
        \"\"\"Nhân bản template\"\"\"
        content = self.get_template(name)
        if not content:
            return False
        
        return self.create_template(new_name, content)
    
    def preview_template(self, name: str, data: Dict) -> Optional[str]:
        \"\"\"Xem trước template\"\"\"
        return self.render_template(name, data)
    
    def get_template_stats(self) -> Dict:
        \"\"\"Lấy thống kê template\"\"\"
        templates = self.list_templates()
        
        total_size = sum(t.get('size', 0) for t in templates)
        avg_size = total_size / len(templates) if templates else 0
        
        return {
            'total_templates': len(templates),
            'total_size': total_size,
            'average_size': avg_size,
            'largest_template': max(templates, key=lambda x: x.get('size', 0)) if templates else None,
            'smallest_template': min(templates, key=lambda x: x.get('size', 0)) if templates else None
        }
    
    def export_template(self, name: str, output_path: str) -> bool:
        \"\"\"Xuất template ra file\"\"\"
        content = self.get_template(name)
        if not content:
            return False
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            self.logger.error(f"Failed to export template {name}: {e}")
            return False
    
    def import_template(self, file_path: str, name: str = None) -> bool:
        \"\"\"Import template từ file\"\"\"
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if not name:
                name = Path(file_path).stem
            
            return self.create_template(name, content)
            
        except Exception as e:
            self.logger.error(f"Failed to import template from {file_path}: {e}")
            return False
