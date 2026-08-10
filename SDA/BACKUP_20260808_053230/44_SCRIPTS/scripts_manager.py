\"\"\"
SCRIPTS MANAGER - Quản lý script
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json
import os
import uuid


class ScriptsManager:
    \"\"\"Quản lý script\"\"\"
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = False
        self._scripts = {}
        self._executions = {}
        self._templates = {}
        self.logger = logging.getLogger(__name__)
        self._config = {}
        
        self._load_config()
    
    def _load_config(self):
        \"\"\"Load configuration\"\"\"
        self._config = {
            'script_dir': 'scripts/',
            'temp_dir': 'temp/',
            'max_script_size': 1024 * 1024,
            'allowed_languages': ['python', 'javascript', 'bash', 'sql', 'groovy', 'powershell'],
            'default_timeout': 300,
            'max_timeout': 3600,
            'default_memory': 512,
            'max_memory': 4096
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            self._load_scripts()
            self._load_executions()
            self._load_templates()
            self._load_default_scripts()
            self._load_default_templates()
            self._initialized = True
            self.logger.info("ScriptsManager initialized successfully")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize ScriptsManager: {e}")
            return False
    
    def _load_default_scripts(self):
        \"\"\"Load default scripts\"\"\"
        default_scripts = [
            {
                'name': 'Export Data',
                'code': 'export_data',
                'description': 'Script xuất dữ liệu',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Export data function\"\"\"
    data = fetch_data(params)
    return format_data(data, params.get('format', 'csv'))
''',
                'created_by': 'system',
                'parameters': [
                    {'name': 'format', 'type': 'string', 'default': 'csv'},
                    {'name': 'limit', 'type': 'integer', 'default': 100}
                ]
            },
            {
                'name': 'Import Data',
                'code': 'import_data',
                'description': 'Script nhập dữ liệu',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Import data function\"\"\"
    data = read_data(params)
    return process_data(data)
''',
                'created_by': 'system',
                'parameters': [
                    {'name': 'file_path', 'type': 'string', 'required': True},
                    {'name': 'format', 'type': 'string', 'default': 'csv'}
                ]
            },
            {
                'name': 'Generate Report',
                'code': 'generate_report',
                'description': 'Script tạo báo cáo',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Generate report function\"\"\"
    report_id = params.get('report_id')
    data = get_report_data(report_id)
    return generate_report(data)
''',
                'created_by': 'system',
                'parameters': [
                    {'name': 'report_id', 'type': 'string', 'required': True},
                    {'name': 'format', 'type': 'string', 'default': 'pdf'}
                ]
            },
            {
                'name': 'Send Notification',
                'code': 'send_notification',
                'description': 'Script gửi thông báo',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Send notification function\"\"\"
    message = params.get('message')
    recipients = params.get('recipients', [])
    return send_message(message, recipients)
''',
                'created_by': 'system',
                'parameters': [
                    {'name': 'message', 'type': 'string', 'required': True},
                    {'name': 'recipients', 'type': 'array', 'default': []}
                ]
            },
            {
                'name': 'Data Cleanup',
                'code': 'data_cleanup',
                'description': 'Script dọn dẹp dữ liệu',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Data cleanup function\"\"\"
    days = params.get('days', 30)
    return cleanup_data(days)
''',
                'created_by': 'system',
                'parameters': [
                    {'name': 'days', 'type': 'integer', 'default': 30}
                ]
            }
        ]
        
        for script_data in default_scripts:
            existing = self.get_script_by_code(script_data['code'])
            if not existing:
                self.create_script(script_data)
    
    def _load_default_templates(self):
        \"\"\"Load default templates\"\"\"
        default_templates = [
            {
                'name': 'Data Export Template',
                'code': 'data_export_template',
                'description': 'Template cho script xuất dữ liệu',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Export data function\"\"\"
    # TODO: Implement export logic
    data = fetch_data(params)
    return format_data(data, params.get('format', 'csv'))
''',
                'category': 'data',
                'created_by': 'system',
                'variables': [
                    {'name': 'source', 'type': 'string'},
                    {'name': 'format', 'type': 'string', 'default': 'csv'}
                ]
            },
            {
                'name': 'Data Import Template',
                'code': 'data_import_template',
                'description': 'Template cho script nhập dữ liệu',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Import data function\"\"\"
    # TODO: Implement import logic
    data = read_data(params)
    return process_data(data)
''',
                'category': 'data',
                'created_by': 'system'
            },
            {
                'name': 'Report Template',
                'code': 'report_template',
                'description': 'Template cho script tạo báo cáo',
                'language': 'python',
                'content': '''
def main(params):
    \"\"\"Generate report function\"\"\"
    # TODO: Implement report generation
    report_id = params.get('report_id')
    data = get_report_data(report_id)
    return generate_report(data)
''',
                'category': 'report',
                'created_by': 'system'
            }
        ]
        
        for template_data in default_templates:
            existing = self.get_template_by_code(template_data['code'])
            if not existing:
                self.create_template(template_data)
    
    def _load_scripts(self):
        \"\"\"Load scripts from storage\"\"\"
        try:
            if os.path.exists('scripts.json'):
                with open('scripts.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._scripts = data.get('scripts', {})
        except Exception as e:
            self.logger.warning(f"Could not load scripts: {e}")
    
    def _save_scripts(self):
        \"\"\"Save scripts to storage\"\"\"
        try:
            with open('scripts.json', 'w', encoding='utf-8') as f:
                json.dump({'scripts': self._scripts}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to save scripts: {e}")
    
    def _load_executions(self):
        \"\"\"Load executions from storage\"\"\"
        try:
            if os.path.exists('executions.json'):
                with open('executions.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._executions = data.get('executions', {})
        except Exception as e:
            self.logger.warning(f"Could not load executions: {e}")
    
    def _save_executions(self):
        \"\"\"Save executions to storage\"\"\"
        try:
            with open('executions.json', 'w', encoding='utf-8') as f:
                json.dump({'executions': self._executions}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to save executions: {e}")
    
    def _load_templates(self):
        \"\"\"Load templates from storage\"\"\"
        try:
            if os.path.exists('templates.json'):
                with open('templates.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._templates = data.get('templates', {})
        except Exception as e:
            self.logger.warning(f"Could not load templates: {e}")
    
    def _save_templates(self):
        \"\"\"Save templates to storage\"\"\"
        try:
            with open('templates.json', 'w', encoding='utf-8') as f:
                json.dump({'templates': self._templates}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to save templates: {e}")
    
    def create_script(self, data: Dict) -> Dict:
        \"\"\"Tạo script mới\"\"\"
        from .models.script import Script
        
        try:
            existing = self.get_script_by_code(data.get('code'))
            if existing:
                return {'error': f"Script code '{data.get('code')}' already exists"}
            
            script = Script(**data)
            self._scripts[script.id] = script.dict()
            self._save_scripts()
            
            self.logger.info(f"Script created: {script.id} - {script.name}")
            return script.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to create script: {e}")
            return {'error': str(e)}
    
    def get_script(self, script_id: str) -> Optional[Dict]:
        \"\"\"Lấy script\"\"\"
        return self._scripts.get(script_id)
    
    def get_script_by_code(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy script theo code\"\"\"
        for script in self._scripts.values():
            if script.get('code') == code:
                return script
        return None
    
    def get_all_scripts(self, language: str = None, status: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả scripts\"\"\"
        scripts = list(self._scripts.values())
        if language:
            scripts = [s for s in scripts if s.get('language') == language]
        if status:
            scripts = [s for s in scripts if s.get('status') == status]
        return scripts
    
    def update_script(self, script_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật script\"\"\"
        if script_id not in self._scripts:
            return None
        
        script = self._scripts[script_id]
        for key, value in data.items():
            if key in script:
                script[key] = value
        
        script['updated_at'] = datetime.now().isoformat()
        script['version'] = script.get('version', '1.0.0')
        self._save_scripts()
        
        self.logger.info(f"Script updated: {script_id}")
        return script
    
    def delete_script(self, script_id: str) -> bool:
        \"\"\"Xóa script\"\"\"
        if script_id in self._scripts:
            del self._scripts[script_id]
            self._save_scripts()
            self.logger.info(f"Script deleted: {script_id}")
            return True
        return False
    
    def execute_script(self, script_id: str, params: Dict = None, user: str = "system") -> Dict:
        \"\"\"Thực thi script\"\"\"
        from .models.script_execution import ScriptExecution
        
        script = self.get_script(script_id)
        if not script:
            return {'error': 'Script not found'}
        
        if not script.get('is_active'):
            return {'error': 'Script is not active'}
        
        try:
            # Create execution record
            execution = ScriptExecution(
                script_id=script_id,
                script_code=script.get('code'),
                script_name=script.get('name'),
                parameters=params or {},
                user=user
            )
            
            self._executions[execution.id] = execution.dict()
            self._save_executions()
            
            # Update script stats
            script['execution_count'] = script.get('execution_count', 0) + 1
            script['last_executed'] = datetime.now().isoformat()
            self._save_scripts()
            
            # Execute script (simulated)
            result = self._execute(script, execution)
            
            # Update execution
            execution_dict = self._executions[execution.id]
            execution_dict['status'] = 'completed'
            execution_dict['result'] = result
            execution_dict['output'] = str(result)
            execution_dict['end_time'] = datetime.now().isoformat()
            execution_dict['duration'] = 0.5
            
            self._save_executions()
            
            # Update success stats
            script['success_count'] = script.get('success_count', 0) + 1
            self._save_scripts()
            
            self.logger.info(f"Script executed: {script_id}")
            
            return {
                'success': True,
                'execution_id': execution.id,
                'result': result
            }
            
        except Exception as e:
            self.logger.error(f"Script execution failed: {e}")
            
            # Update error stats
            script['error_count'] = script.get('error_count', 0) + 1
            self._save_scripts()
            
            return {'error': str(e)}
    
    def _execute(self, script: Dict, execution: ScriptExecution) -> Any:
        \"\"\"Thực thi script (simulated)\"\"\"
        # Giả lập thực thi script
        params = execution.parameters or {}
        
        if script.get('code') == 'export_data':
            return {'data': 'Exported data', 'format': params.get('format', 'csv')}
        elif script.get('code') == 'import_data':
            return {'data': 'Imported data', 'records': 100}
        elif script.get('code') == 'generate_report':
            return {'report_id': params.get('report_id'), 'status': 'generated'}
        elif script.get('code') == 'send_notification':
            return {'sent': True, 'recipients': params.get('recipients', [])}
        elif script.get('code') == 'data_cleanup':
            return {'cleanup': True, 'days': params.get('days', 30)}
        else:
            return {'status': 'executed', 'params': params}
    
    def create_template(self, data: Dict) -> Dict:
        \"\"\"Tạo template mới\"\"\"
        from .models.script_template import ScriptTemplate
        
        try:
            existing = self.get_template_by_code(data.get('code'))
            if existing:
                return {'error': f"Template code '{data.get('code')}' already exists"}
            
            template = ScriptTemplate(**data)
            self._templates[template.id] = template.dict()
            self._save_templates()
            
            self.logger.info(f"Template created: {template.id} - {template.name}")
            return template.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to create template: {e}")
            return {'error': str(e)}
    
    def get_template(self, template_id: str) -> Optional[Dict]:
        \"\"\"Lấy template\"\"\"
        return self._templates.get(template_id)
    
    def get_template_by_code(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy template theo code\"\"\"
        for template in self._templates.values():
            if template.get('code') == code:
                return template
        return None
    
    def get_all_templates(self, category: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả templates\"\"\"
        templates = list(self._templates.values())
        if category:
            templates = [t for t in templates if t.get('category') == category]
        return templates
    
    def get_execution(self, execution_id: str) -> Optional[Dict]:
        \"\"\"Lấy execution\"\"\"
        return self._executions.get(execution_id)
    
    def get_all_executions(self, script_id: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả executions\"\"\"
        executions = list(self._executions.values())
        if script_id:
            executions = [e for e in executions if e.get('script_id') == script_id]
        return executions
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        scripts = self._scripts.values()
        executions = self._executions.values()
        templates = self._templates.values()
        
        return {
            'total_scripts': len(scripts),
            'active_scripts': len([s for s in scripts if s.get('is_active')]),
            'total_executions': len(executions),
            'success_executions': len([e for e in executions if e.get('status') == 'completed']),
            'failed_executions': len([e for e in executions if e.get('status') == 'failed']),
            'total_templates': len(templates),
            'by_language': self._count_by_language(scripts),
            'avg_duration': sum(s.get('avg_duration', 0) for s in scripts) / len(scripts) if scripts else 0
        }
    
    def _count_by_language(self, scripts) -> Dict:
        \"\"\"Đếm theo ngôn ngữ\"\"\"
        counts = {}
        for script in scripts:
            language = script.get('language', 'unknown')
            counts[language] = counts.get(language, 0) + 1
        return counts
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'scripts_count': len(self._scripts),
            'executions_count': len(self._executions),
            'templates_count': len(self._templates),
            'timestamp': datetime.now().isoformat()
        }
