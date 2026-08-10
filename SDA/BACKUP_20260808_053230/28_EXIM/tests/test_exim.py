\"\"\"
TEST EXIM SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from exim_manager import EximManager
from exim_exporter import EximExporter
from exim_importer import EximImporter
from exim_validator import EximValidator
from exim_mapper import EximMapper
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_exim():
    print(\"=\" * 60)
    print(\"TESTING EXIM - EXPORT/IMPORT SYSTEM\")
    print(\"=\" * 60)
    
    print(\"\\n1. Initializing EXIM Components...\")
    manager = EximManager()
    exporter = EximExporter()
    importer = EximImporter()
    validator = EximValidator()
    mapper = EximMapper()
    
    manager.initialize()
    exporter.initialize()
    importer.initialize()
    validator.initialize()
    mapper.initialize()
    print(\"   ✓ All components initialized\")
    
    print(\"\\n2. Creating Export Job...\")
    export_data = {
        'name': 'Customer Export',
        'description': 'Export customer data to CSV',
        'type': 'export',
        'source_type': 'database',
        'target_type': 'csv',
        'created_by': 'admin',
        'mapping': {'id': 'customer_id', 'name': 'customer_name'}
    }
    
    job = manager.create_job(export_data)
    job_id = job.get('id')
    print(f\"   ✓ Export job created: {job_id}\")
    print(f\"   Name: {job.get('name')}\")
    
    print(\"\\n3. Creating Import Job...\")
    import_data = {
        'name': 'Customer Import',
        'description': 'Import customer data from CSV',
        'type': 'import',
        'source_type': 'file',
        'target_type': 'database',
        'created_by': 'admin',
        'validation_rules': [
            {'field': 'id', 'validator': 'required'},
            {'field': 'email', 'validator': 'email'}
        ]
    }
    
    job2 = manager.create_job(import_data)
    job2_id = job2.get('id')
    print(f\"   ✓ Import job created: {job2_id}\")
    print(f\"   Name: {job2.get('name')}\")
    
    print(\"\\n4. Testing Export...\")
    sample_data = [
        {'id': 1, 'name': 'John Doe', 'email': 'john@example.com'},
        {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com'}
    ]
    
    export_result = exporter.export(sample_data, 'csv')
    if export_result.get('success'):
        print(f\"   ✓ Export successful: {export_result.get('records')} records\")
        print(f\"   Format: {export_result.get('format')}\")
        print(f\"   Filename: {export_result.get('filename')}\")
    
    print(\"\\n5. Testing Import...\")
    csv_content = \"id,name,email\\n1,John Doe,john@example.com\\n2,Jane Smith,jane@example.com\"
    import_result = importer.import_data(csv_content, 'csv')
    
    if import_result.get('success'):
        print(f\"   ✓ Import successful: {import_result.get('records')} records\")
    
    print(\"\\n6. Testing Validation...\")
    validation_rules = [
        {'field': 'id', 'validator': 'required'},
        {'field': 'email', 'validator': 'email'}
    ]
    
    test_data = [
        {'id': 1, 'email': 'test@example.com'},
        {'id': 2, 'email': 'invalid-email'},
        {'id': '', 'email': 'test2@example.com'}
    ]
    
    validation_result = validator.validate(test_data, validation_rules)
    print(f\"   ✓ Valid rows: {validation_result.get('valid_rows')}\")
    print(f\"   ✓ Error rows: {validation_result.get('error_rows')}\")
    
    print(\"\\n7. Testing Mapping...\")
    mapping = {'id': 'customer_id', 'name': 'customer_name', 'email': 'customer_email'}
    mapped_data = mapper.map_data(sample_data, mapping)
    print(f\"   ✓ Mapped {len(mapped_data)} records\")
    if mapped_data:
        print(f\"   ✓ First mapped record: {mapped_data[0]}\")
    
    print(\"\\n8. Statistics:\")
    stats = manager.get_statistics()
    for key, value in stats.items():
        print(f\"   {key}: {value}\")
    
    print(\"\\n9. Health Check:\")
    health = manager.health_check()
    print(f\"   Status: {health.get('status')}\")
    print(f\"   Jobs Count: {health.get('jobs_count')}\")
    print(f\"   Initialized: {health.get('initialized')}\")
    
    print(\"\\n\" + \"=\" * 60)
    print(\"TEST COMPLETED\")
    print(\"=\" * 60)


if __name__ == \"__main__\":
    setup_logging()
    test_exim()
