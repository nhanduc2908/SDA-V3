\"\"\"
TEST SCRIPTS SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts_manager import ScriptsManager
from scripts_executor import ScriptsExecutor
from scripts_validator import ScriptsValidator
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_scripts():
    print(\"=\" * 60)
    print(\"TESTING SCRIPTS - SCRIPT MANAGEMENT SYSTEM\")
    print(\"=\" * 60)
    
    print(\"\\n1. Initializing Components...\")
    manager = ScriptsManager()
    executor = ScriptsExecutor()
    validator = ScriptsValidator()
    
    manager.initialize()
    executor.initialize()
    validator.initialize()
    print(\"   ✓ All components initialized\")
    
    print(\"\\n2. Creating Scripts...\")
    scripts = [
        {
            'name': 'Test Script',
            'code': 'test_script',
            'description': 'Script test',
            'language': 'python',
            'content': 'def main(): return \"Hello World\"',
            'created_by': 'admin'
        },
        {
            'name': 'Data Processor',
            'code': 'data_processor',
            'description': 'Xử lý dữ liệu',
            'language': 'python',
            'content': 'def main(data): return processed_data',
            'created_by': 'admin',
            'parameters': [
                {'name': 'data', 'type': 'array', 'required': True}
            ]
        }
    ]
    
    for script_data in scripts:
        result = manager.create_script(script_data)
        if result.get('id'):
            print(f\"   ✓ Script created: {result.get('code')} - {result.get('id')}\")
        else:
            print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n3. Activating Scripts...\")
    for script_data in scripts:
        script = manager.get_script_by_code(script_data['code'])
        if script:
            result = manager.update_script(script['id'], {'status': 'active', 'is_active': True})
            if result:
                print(f\"   ✓ Script activated: {script_data['code']}\")
    
    print(\"\\n4. Validating Scripts...\")
    for script_data in scripts:
        script = manager.get_script_by_code(script_data['code'])
        if script:
            result = validator.validate(script)
            if result.get('valid'):
                print(f\"   ✓ Script valid: {script_data['code']}\")
            else:
                print(f\"   ✗ Script invalid: {result.get('error')}\")
    
    print(\"\\n5. Executing Scripts...\")
    for script_data in scripts:
        script = manager.get_script_by_code(script_data['code'])
        if script:
            result = manager.execute_script(script['id'], {}, 'admin')
            if result.get('success'):
                print(f\"   ✓ Script executed: {script_data['code']}\")
                print(f\"     Result: {result.get('result')}\")
            else:
                print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n6. Getting Executions...\")
    executions = manager.get_all_executions()
    print(f\"   ✓ Total executions: {len(executions)}\")
    
    print(\"\\n7. Creating Templates...\")
    templates = [
        {
            'name': 'Export Template',
            'code': 'export_template',
            'description': 'Template xuất dữ liệu',
            'language': 'python',
            'content': 'def main(): return \"exported\"',
            'category': 'data',
            'created_by': 'admin'
        }
    ]
    
    for template_data in templates:
        result = manager.create_template(template_data)
        if result.get('id'):
            print(f\"   ✓ Template created: {result.get('code')}\")
        else:
            print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n8. Getting Templates...\")
    all_templates = manager.get_all_templates()
    print(f\"   ✓ Total templates: {len(all_templates)}\")
    
    print(\"\\n9. Statistics:\")
    stats = manager.get_statistics()
    for key, value in stats.items():
        print(f\"   {key}: {value}\")
    
    print(\"\\n10. Health Check:\")
    health = manager.health_check()
    print(f\"   Status: {health.get('status')}\")
    print(f\"   Scripts: {health.get('scripts_count')}\")
    print(f\"   Executions: {health.get('executions_count')}\")
    print(f\"   Templates: {health.get('templates_count')}\")
    
    print(\"\\n\" + \"=\" * 60)
    print(\"TEST COMPLETED\")
    print(\"=\" * 60)


if __name__ == \"__main__\":
    setup_logging()
    test_scripts()
