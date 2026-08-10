\"\"\"
HUB MANAGER - Quản lý hub
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json
import os


class HubManager:
    \"\"\"Quản lý HUB\"\"\"
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = False
        self._systems = {}
        self._routes = {}
        self._messages = {}
        self._events = {}
        self.logger = logging.getLogger(__name__)
        self._config = {}
        
        self._load_config()
    
    def _load_config(self):
        \"\"\"Load configuration\"\"\"
        self._config = {
            'max_message_size': 10 * 1024 * 1024,
            'message_ttl': 3600,
            'queue_size': 10000,
            'max_retry': 3,
            'timeout': 30,
            'log_level': 'INFO'
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            self._load_systems()
            self._load_routes()
            self._load_default_systems()
            self._load_default_routes()
            self._initialized = True
            self.logger.info("HubManager initialized successfully")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize HubManager: {e}")
            return False
    
    def _load_default_systems(self):
        \"\"\"Load default systems\"\"\"
        default_systems = [
            {
                'name': 'RMS System',
                'code': 'RMS',
                'system_type': 'rms',
                'connection_type': 'rest',
                'endpoint': 'http://localhost:8000',
                'auth_type': 'api_key',
                'created_by': 'system'
            },
            {
                'name': 'EXIM System',
                'code': 'EXIM',
                'system_type': 'exim',
                'connection_type': 'rest',
                'endpoint': 'http://localhost:8001',
                'auth_type': 'api_key',
                'created_by': 'system'
            },
            {
                'name': 'WFS System',
                'code': 'WFS',
                'system_type': 'wfs',
                'connection_type': 'rest',
                'endpoint': 'http://localhost:8002',
                'auth_type': 'api_key',
                'created_by': 'system'
            }
        ]
        
        for system_data in default_systems:
            existing = self.get_system_by_code(system_data['code'])
            if not existing:
                self.register_system(system_data)
    
    def _load_default_routes(self):
        \"\"\"Load default routes\"\"\"
        default_routes = [
            {
                'name': 'RMS to EXIM Export',
                'source': 'RMS',
                'target': 'EXIM',
                'action': 'export_data',
                'path': '/api/export',
                'methods': ['POST'],
                'created_by': 'system'
            },
            {
                'name': 'EXIM to WFS Workflow',
                'source': 'EXIM',
                'target': 'WFS',
                'action': 'start_workflow',
                'path': '/api/workflow/start',
                'methods': ['POST'],
                'created_by': 'system'
            },
            {
                'name': 'WFS to RMS Report',
                'source': 'WFS',
                'target': 'RMS',
                'action': 'get_report',
                'path': '/api/report/get',
                'methods': ['GET'],
                'created_by': 'system'
            }
        ]
        
        for route_data in default_routes:
            self.create_route(route_data)
    
    def _load_systems(self):
        \"\"\"Load systems from storage\"\"\"
        try:
            if os.path.exists('hub_systems.json'):
                with open('hub_systems.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._systems = data.get('systems', {})
        except Exception as e:
            self.logger.warning(f"Could not load systems: {e}")
    
    def _save_systems(self):
        \"\"\"Save systems to storage\"\"\"
        try:
            with open('hub_systems.json', 'w', encoding='utf-8') as f:
                json.dump({'systems': self._systems}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to save systems: {e}")
    
    def _load_routes(self):
        \"\"\"Load routes from storage\"\"\"
        try:
            if os.path.exists('hub_routes.json'):
                with open('hub_routes.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._routes = data.get('routes', {})
        except Exception as e:
            self.logger.warning(f"Could not load routes: {e}")
    
    def _save_routes(self):
        \"\"\"Save routes to storage\"\"\"
        try:
            with open('hub_routes.json', 'w', encoding='utf-8') as f:
                json.dump({'routes': self._routes}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to save routes: {e}")
    
    def register_system(self, data: Dict) -> Dict:
        \"\"\"Đăng ký hệ thống\"\"\"
        from .models.hub_system import HubSystem
        
        try:
            # Check if system code already exists
            existing = self.get_system_by_code(data.get('code'))
            if existing:
                return {'error': f"System code '{data.get('code')}' already exists"}
            
            system = HubSystem(**data)
            self._systems[system.id] = system.dict()
            self._save_systems()
            
            self.logger.info(f"System registered: {system.id} - {system.name}")
            return system.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to register system: {e}")
            return {'error': str(e)}
    
    def get_system(self, system_id: str) -> Optional[Dict]:
        \"\"\"Lấy hệ thống\"\"\"
        return self._systems.get(system_id)
    
    def get_system_by_code(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy hệ thống theo code\"\"\"
        for system in self._systems.values():
            if system.get('code') == code:
                return system
        return None
    
    def get_all_systems(self, system_type: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả hệ thống\"\"\"
        systems = list(self._systems.values())
        if system_type:
            systems = [s for s in systems if s.get('system_type') == system_type]
        return systems
    
    def update_system(self, system_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật hệ thống\"\"\"
        if system_id not in self._systems:
            return None
        
        system = self._systems[system_id]
        for key, value in data.items():
            if key in system:
                system[key] = value
        
        system['updated_at'] = datetime.now().isoformat()
        self._save_systems()
        self.logger.info(f"System updated: {system_id}")
        return system
    
    def delete_system(self, system_id: str) -> bool:
        \"\"\"Xóa hệ thống\"\"\"
        if system_id in self._systems:
            del self._systems[system_id]
            self._save_systems()
            self.logger.info(f"System deleted: {system_id}")
            return True
        return False
    
    def create_route(self, data: Dict) -> Dict:
        \"\"\"Tạo route\"\"\"
        from .models.hub_route import HubRoute
        
        try:
            # Check if source and target exist
            source = self.get_system_by_code(data.get('source'))
            target = self.get_system_by_code(data.get('target'))
            
            if not source:
                return {'error': f"Source system '{data.get('source')}' not found"}
            if not target:
                return {'error': f"Target system '{data.get('target')}' not found"}
            
            route = HubRoute(**data)
            self._routes[route.id] = route.dict()
            self._save_routes()
            
            self.logger.info(f"Route created: {route.id} - {route.name}")
            return route.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to create route: {e}")
            return {'error': str(e)}
    
    def get_route(self, route_id: str) -> Optional[Dict]:
        \"\"\"Lấy route\"\"\"
        return self._routes.get(route_id)
    
    def get_all_routes(self) -> List[Dict]:
        \"\"\"Lấy tất cả routes\"\"\"
        return list(self._routes.values())
    
    def update_route(self, route_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật route\"\"\"
        if route_id not in self._routes:
            return None
        
        route = self._routes[route_id]
        for key, value in data.items():
            if key in route:
                route[key] = value
        
        route['updated_at'] = datetime.now().isoformat()
        self._save_routes()
        self.logger.info(f"Route updated: {route_id}")
        return route
    
    def delete_route(self, route_id: str) -> bool:
        \"\"\"Xóa route\"\"\"
        if route_id in self._routes:
            del self._routes[route_id]
            self._save_routes()
            self.logger.info(f"Route deleted: {route_id}")
            return True
        return False
    
    def send_message(self, message: Dict) -> Dict:
        \"\"\"Gửi tin nhắn\"\"\"
        from .models.hub_message import HubMessage
        
        try:
            # Validate source and target
            source = self.get_system_by_code(message.get('source'))
            target = self.get_system_by_code(message.get('target'))
            
            if not source:
                return {'error': f"Source system '{message.get('source')}' not found"}
            if not target:
                return {'error': f"Target system '{message.get('target')}' not found"}
            
            msg = HubMessage(**message)
            self._messages[msg.id] = msg.dict()
            
            # Update statistics
            self._update_system_stats(source['id'], 'request')
            
            self.logger.info(f"Message sent: {msg.id} from {msg.source} to {msg.target}")
            
            # Process message
            result = self._process_message(msg)
            
            # Update statistics on success
            if result.get('success'):
                self._update_system_stats(source['id'], 'success')
            
            return {
                'success': True,
                'message_id': msg.id,
                'result': result
            }
            
        except Exception as e:
            self.logger.error(f"Failed to send message: {e}")
            return {'error': str(e)}
    
    def _process_message(self, message: HubMessage) -> Dict:
        \"\"\"Xử lý tin nhắn\"\"\"
        # Find route
        route = None
        for r in self._routes.values():
            if (r.get('source') == message.source and 
                r.get('target') == message.target and
                r.get('action') == message.action):
                route = r
                break
        
        if not route:
            return {'error': 'No route found'}
        
        # Process based on target system
        if message.target == 'RMS':
            return self._process_rms(message)
        elif message.target == 'EXIM':
            return self._process_exim(message)
        elif message.target == 'WFS':
            return self._process_wfs(message)
        else:
            return {'data': {'status': 'processed', 'message': 'Unknown target'}}
    
    def _process_rms(self, message: HubMessage) -> Dict:
        \"\"\"Xử lý RMS\"\"\"
        action = message.action
        
        if action == 'get_report':
            return {'data': {'report_id': '123', 'name': 'Sample Report', 'status': 'completed'}}
        elif action == 'create_report':
            return {'data': {'report_id': '456', 'status': 'created'}}
        elif action == 'generate_report':
            return {'data': {'report_id': '789', 'status': 'generated'}}
        elif action == 'export_data':
            return {'data': {'export_id': '101', 'status': 'completed'}}
        else:
            return {'data': {'status': 'unknown_action'}}
    
    def _process_exim(self, message: HubMessage) -> Dict:
        \"\"\"Xử lý EXIM\"\"\"
        action = message.action
        
        if action == 'export_data':
            return {'data': {'export_id': '201', 'status': 'completed', 'records': 100}}
        elif action == 'import_data':
            return {'data': {'import_id': '202', 'status': 'completed', 'records': 50}}
        elif action == 'convert_data':
            return {'data': {'convert_id': '203', 'status': 'completed'}}
        else:
            return {'data': {'status': 'unknown_action'}}
    
    def _process_wfs(self, message: HubMessage) -> Dict:
        \"\"\"Xử lý WFS\"\"\"
        action = message.action
        
        if action == 'start_workflow':
            return {'data': {'workflow_id': '301', 'status': 'running'}}
        elif action == 'get_workflow':
            return {'data': {'workflow_id': '302', 'name': 'Sample Workflow', 'status': 'active'}}
        elif action == 'approve_workflow':
            return {'data': {'workflow_id': '303', 'status': 'approved'}}
        else:
            return {'data': {'status': 'unknown_action'}}
    
    def _update_system_stats(self, system_id: str, type: str):
        \"\"\"Cập nhật thống kê\"\"\"
        system = self._systems.get(system_id)
        if system:
            system['request_count'] = system.get('request_count', 0) + 1
            if type == 'success':
                system['success_count'] = system.get('success_count', 0) + 1
            elif type == 'error':
                system['error_count'] = system.get('error_count', 0) + 1
            self._save_systems()
    
    def emit_event(self, event: Dict) -> Dict:
        \"\"\"Phát event\"\"\"
        from .models.hub_event import HubEvent
        
        try:
            evt = HubEvent(**event)
            self._events[evt.id] = evt.dict()
            
            self.logger.info(f"Event emitted: {evt.id} - {evt.name}")
            
            return {
                'success': True,
                'event_id': evt.id
            }
            
        except Exception as e:
            self.logger.error(f"Failed to emit event: {e}")
            return {'error': str(e)}
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        systems = self._systems.values()
        routes = self._routes.values()
        messages = self._messages.values()
        events = self._events.values()
        
        return {
            'total_systems': len(systems),
            'active_systems': len([s for s in systems if s.get('is_active')]),
            'total_routes': len(routes),
            'active_routes': len([r for r in routes if r.get('is_active')]),
            'total_messages': len(messages),
            'pending_messages': len([m for m in messages if m.get('status') == 'pending']),
            'total_events': len(events),
            'by_type': self._count_by_type(systems),
            'by_status': self._count_by_status(systems)
        }
    
    def _count_by_type(self, systems) -> Dict:
        \"\"\"Đếm theo loại\"\"\"
        counts = {}
        for system in systems:
            stype = system.get('system_type', 'unknown')
            counts[stype] = counts.get(stype, 0) + 1
        return counts
    
    def _count_by_status(self, systems) -> Dict:
        \"\"\"Đếm theo trạng thái\"\"\"
        counts = {}
        for system in systems:
            status = system.get('status', 'unknown')
            counts[status] = counts.get(status, 0) + 1
        return counts
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'systems_count': len(self._systems),
            'routes_count': len(self._routes),
            'messages_count': len(self._messages),
            'events_count': len(self._events),
            'timestamp': datetime.now().isoformat()
        }
