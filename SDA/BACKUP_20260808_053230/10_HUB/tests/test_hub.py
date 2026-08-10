\"\"\"
TEST HUB SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hub_manager import HubManager
from hub_gateway import HubGateway
from hub_router import HubRouter
from hub_connector import HubConnector
from hub_handler import HubHandler
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_hub():
    print(\"=\" * 60)
    print(\"TESTING HUB - INTEGRATION HUB SYSTEM\")
    print(\"=\" * 60)
    
    print(\"\\n1. Initializing HUB Components...\")
    manager = HubManager()
    gateway = HubGateway()
    router = HubRouter()
    connector = HubConnector()
    handler = HubHandler()
    
    manager.initialize()
    gateway.initialize()
    router.initialize()
    connector.initialize()
    handler.initialize()
    print(\"   ✓ All components initialized\")
    
    print(\"\\n2. Registering Systems...\")
    systems = [
        {
            'name': 'RMS System',
            'code': 'RMS',
            'system_type': 'rms',
            'connection_type': 'rest',
            'endpoint': 'http://localhost:8000',
            'auth_type': 'api_key',
            'created_by': 'admin'
        },
        {
            'name': 'EXIM System', 
            'code': 'EXIM',
            'system_type': 'exim',
            'connection_type': 'rest',
            'endpoint': 'http://localhost:8001',
            'auth_type': 'api_key',
            'created_by': 'admin'
        },
        {
            'name': 'WFS System',
            'code': 'WFS',
            'system_type': 'wfs',
            'connection_type': 'rest',
            'endpoint': 'http://localhost:8002',
            'auth_type': 'api_key',
            'created_by': 'admin'
        }
    ]
    
    for system_data in systems:
        system = manager.register_system(system_data)
        if system.get('id'):
            print(f\"   ✓ System registered: {system.get('code')} - {system.get('id')}\")
        else:
            print(f\"   ✗ Failed: {system.get('error')}\")
    
    print(\"\\n3. Creating Routes...\")
    routes = [
        {
            'name': 'RMS to EXIM Export',
            'source': 'RMS',
            'target': 'EXIM',
            'action': 'export_data',
            'path': '/api/export',
            'methods': ['POST'],
            'created_by': 'admin'
        },
        {
            'name': 'EXIM to WFS Workflow',
            'source': 'EXIM',
            'target': 'WFS',
            'action': 'start_workflow',
            'path': '/api/workflow/start',
            'methods': ['POST'],
            'created_by': 'admin'
        },
        {
            'name': 'WFS to RMS Report',
            'source': 'WFS',
            'target': 'RMS',
            'action': 'get_report',
            'path': '/api/report/get',
            'methods': ['GET'],
            'created_by': 'admin'
        },
        {
            'name': 'RMS to WFS Approval',
            'source': 'RMS',
            'target': 'WFS',
            'action': 'approve_workflow',
            'path': '/api/approve',
            'methods': ['POST'],
            'created_by': 'admin'
        }
    ]
    
    for route_data in routes:
        route = manager.create_route(route_data)
        if route.get('id'):
            print(f\"   ✓ Route created: {route.get('name')}\")
        else:
            print(f\"   ✗ Failed: {route.get('error')}\")
    
    print(\"\\n4. Adding Routes to Router...\")
    for route_data in routes:
        router.add_route(route_data)
    print(f\"   ✓ Added {len(routes)} routes to router\")
    
    print(\"\\n5. Connecting to Systems...\")
    for system_data in systems:
        connector.connect(system_data)
        print(f\"   ✓ Connected to: {system_data.get('code')}\")
    
    print(\"\\n6. Sending Messages...\")
    messages = [
        {
            'type': 'request',
            'action': 'export_data',
            'source': 'RMS',
            'target': 'EXIM',
            'payload': {'format': 'csv', 'records': 100}
        },
        {
            'type': 'request',
            'action': 'start_workflow',
            'source': 'EXIM',
            'target': 'WFS',
            'payload': {'workflow': 'approval', 'data': 'sample'}
        },
        {
            'type': 'request',
            'action': 'get_report',
            'source': 'WFS',
            'target': 'RMS',
            'payload': {'report_id': '123'}
        },
        {
            'type': 'request',
            'action': 'approve_workflow',
            'source': 'RMS',
            'target': 'WFS',
            'payload': {'workflow_id': '301', 'approver': 'admin'}
        }
    ]
    
    for msg in messages:
        result = manager.send_message(msg)
        if result.get('success'):
            print(f\"   ✓ Message sent: {msg.get('action')} from {msg.get('source')} to {msg.get('target')}\")
        else:
            print(f\"   ✗ Message failed: {result.get('error')}\")
    
    print(\"\\n7. Testing Gateway...\")
    for msg in messages:
        result = gateway.route_request(msg)
        if result.get('success'):
            print(f\"   ✓ Gateway routed: {msg.get('action')}\")
        else:
            print(f\"   ✗ Gateway failed: {result.get('error')}\")
    
    print(\"\\n8. Testing Handler...\")
    for msg in messages:
        result = handler.handle_request(msg)
        if result.get('success'):
            print(f\"   ✓ Handler processed: {msg.get('action')}\")
        else:
            print(f\"   ✗ Handler failed: {result.get('error')}\")
    
    print(\"\\n9. Emitting Events...\")
    events = [
        {
            'name': 'report_generated',
            'type': 'business',
            'source': 'RMS',
            'payload': {'report_id': '123', 'status': 'completed'}
        },
        {
            'name': 'export_completed',
            'type': 'business',
            'source': 'EXIM',
            'payload': {'export_id': '456', 'records': 100}
        }
    ]
    
    for evt in events:
        result = manager.emit_event(evt)
        if result.get('success'):
            print(f\"   ✓ Event emitted: {evt.get('name')}\")
        else:
            print(f\"   ✗ Event failed: {result.get('error')}\")
    
    print(\"\\n10. Statistics:\")
    stats = manager.get_statistics()
    for key, value in stats.items():
        print(f\"   {key}: {value}\")
    
    print(\"\\n11. Health Check:\")
    health = manager.health_check()
    print(f\"   Status: {health.get('status')}\")
    print(f\"   Systems: {health.get('systems_count')}\")
    print(f\"   Routes: {health.get('routes_count')}\")
    print(f\"   Messages: {health.get('messages_count')}\")
    print(f\"   Events: {health.get('events_count')}\")
    
    print(\"\\n\" + \"=\" * 60)
    print(\"TEST COMPLETED\")
    print(\"=\" * 60)


if __name__ == \"__main__\":
    setup_logging()
    test_hub()
