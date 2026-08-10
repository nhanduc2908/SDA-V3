\"\"\"
TEST INT SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from int_manager import IntManager
from int_connector import IntConnector
from int_transformer import IntTransformer
from int_validator import IntValidator
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_int():
    print(\"=\" * 60)
    print(\"TESTING INT - INTEGRATION SYSTEM\")
    print(\"=\" * 60)
    
    print(\"\\n1. Initializing INT Components...\")
    manager = IntManager()
    connector = IntConnector()
    transformer = IntTransformer()
    validator = IntValidator()
    
    manager.initialize()
    connector.initialize()
    transformer.initialize()
    validator.initialize()
    print(\"   ✓ All components initialized\")
    
    print(\"\\n2. Creating Integrations...\")
    integrations = [
        {
            'name': 'Customer Sync ERP to CRM',
            'code': 'CUST_SYNC',
            'integration_type': 'api',
            'direction': 'outbound',
            'source_system': 'ERP',
            'source_type': 'database',
            'target_system': 'CRM',
            'target_type': 'api',
            'created_by': 'admin',
            'mapping': {'id': 'customer_id', 'name': 'customer_name', 'email': 'email'}
        },
        {
            'name': 'Sales Order Sync',
            'code': 'ORDER_SYNC',
            'integration_type': 'message',
            'direction': 'bidirectional',
            'source_system': 'CRM',
            'source_type': 'queue',
            'target_system': 'ERP',
            'target_type': 'api',
            'created_by': 'admin',
            'mapping': {'order_id': 'order_number', 'amount': 'total_amount'}
        }
    ]
    
    for int_data in integrations:
        result = manager.create_integration(int_data)
        if result.get('id'):
            print(f\"   ✓ Integration created: {result.get('code')} - {result.get('id')}\")
        else:
            print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n3. Creating Mappings...\")
    mappings = [
        {
            'name': 'Customer Name Mapping',
            'source_field': 'full_name',
            'source_type': 'string',
            'target_field': 'customer_name',
            'target_type': 'string',
            'required': True,
            'created_by': 'admin'
        },
        {
            'name': 'Email Mapping',
            'source_field': 'email_address',
            'source_type': 'string',
            'target_field': 'email',
            'target_type': 'string',
            'required': True,
            'created_by': 'admin',
            'validation_rules': ['email']
        }
    ]
    
    for map_data in mappings:
        result = manager.create_mapping(map_data)
        if result.get('id'):
            print(f\"   ✓ Mapping created: {result.get('name')}\")
        else:
            print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n4. Testing Transformer...\")
    sample_data = [
        {'name': 'john doe', 'email': 'JOHN@EXAMPLE.COM', 'price': '1000'},
        {'name': 'jane smith', 'email': 'JANE@EXAMPLE.COM', 'price': '2000'}
    ]
    
    transformations = [
        {'field': 'name', 'transformer': 'upper'},
        {'field': 'email', 'transformer': 'lower'},
        {'field': 'price', 'transformer': 'number_format', 'params': {'decimals': 2}}
    ]
    
    transformed = transformer.transform(sample_data, transformations)
    print(f\"   ✓ Transformed {len(transformed)} records\")
    if transformed:
        print(f\"   ✓ First record: {transformed[0]}\")
    
    print(\"\\n5. Testing Validator...\")
    validation_rules = [
        {'field': 'name', 'validator': 'required'},
        {'field': 'email', 'validator': 'email'}
    ]
    
    test_data = [
        {'name': 'John Doe', 'email': 'john@example.com'},
        {'name': 'Jane Smith', 'email': 'invalid-email'},
        {'name': '', 'email': 'jane@example.com'}
    ]
    
    validation_result = validator.validate(test_data, validation_rules)
    print(f\"   ✓ Valid rows: {validation_result.get('valid_rows')}\")
    print(f\"   ✓ Error rows: {validation_result.get('error_rows')}\")
    
    print(\"\\n6. Testing Connector...\")
    connector.connect('ERP', {'host': 'localhost', 'port': 8000})
    connector.connect('CRM', {'host': 'localhost', 'port': 8001})
    
    connections = connector.get_all_connections()
    print(f\"   ✓ Connected to {len(connections)} systems\")
    
    print(\"\\n7. Executing Integration...\")
    integration = manager.get_integration_by_code('CUST_SYNC')
    if integration:
        result = manager.execute_integration(integration['id'])
        if result.get('success'):
            print(f\"   ✓ Integration executed: {result.get('records')} records\")
        else:
            print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n8. Statistics:\")
    stats = manager.get_statistics()
    for key, value in stats.items():
        print(f\"   {key}: {value}\")
    
    print(\"\\n9. Health Check:\")
    health = manager.health_check()
    print(f\"   Status: {health.get('status')}\")
    print(f\"   Integrations: {health.get('integrations_count')}\")
    print(f\"   Mappings: {health.get('mappings_count')}\")
    
    print(\"\\n\" + \"=\" * 60)
    print(\"TEST COMPLETED\")
    print(\"=\" * 60)


if __name__ == \"__main__\":
    setup_logging()
    test_int()
