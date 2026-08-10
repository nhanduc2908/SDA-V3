# hub_manager.py
# HUB Manager - Complete version

import logging
from datetime import datetime
from typing import Dict, Any, Optional, List
import json

class HubManager:
    """Complete HUB Manager"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.initialized = True
        self.systems = {}
        self._message_history = []
        self.name = "HUB"
        self.status = "running"
        self._connected_systems = []
        self._system_status = {}
        
        self.logger.info("✅ HUB Manager initialized")
    
    def get_status(self) -> Dict[str, Any]:
        """Get HUB status"""
        return {
            "initialized": self.initialized,
            "status": self.status,
            "systems": len(self.systems),
            "connected_systems": len(self._connected_systems),
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
            "name": self.name,
            "message_history": len(self._message_history)
        }
    
    def handle_message(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Handle incoming message from any system"""
        # Thêm timestamp nếu chưa có
        if 'timestamp' not in message:
            message['timestamp'] = datetime.now().isoformat()
        
        # Lưu vào history
        self._message_history.append(message)
        
        # Xử lý theo loại message
        cmd = message.get('cmd', message.get('type', 'unknown'))
        
        response = {
            "status": "received",
            "message_id": message.get('id', f"msg_{len(self._message_history)}"),
            "target": message.get('target', 'unknown'),
            "command": cmd,
            "timestamp": datetime.now().isoformat(),
            "processed": True,
            "result": "OK"
        }
        
        # Xử lý các command đặc biệt
        if cmd == 'register':
            system_name = message.get('system_name')
            if system_name:
                self.register_system(system_name, message.get('info', {}))
                response['result'] = f"System {system_name} registered"
        
        elif cmd == 'get_status':
            system_name = message.get('system_name')
            if system_name and system_name in self._system_status:
                response['result'] = self._system_status[system_name]
            else:
                response['result'] = self.get_status()
        
        elif cmd == 'health_check':
            response['result'] = "healthy"
        
        return response
    
    def send_message(self, target: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Send message to target system"""
        message = {
            "id": f"msg_{target}_{int(datetime.now().timestamp())}",
            "target": target,
            "payload": payload,
            "timestamp": datetime.now().isoformat(),
            "source": "HUB"
        }
        
        # Lưu vào history
        self._message_history.append(message)
        
        return {
            "status": "sent",
            "message_id": message["id"],
            "target": target,
            "timestamp": datetime.now().isoformat(),
            "payload": payload
        }
    
    def register_system(self, system_name: str, system_info: Dict[str, Any] = None) -> bool:
        """Register a system with HUB"""
        if system_info is None:
            system_info = {}
        
        self.systems[system_name] = system_info
        if system_name not in self._connected_systems:
            self._connected_systems.append(system_name)
        
        # Cập nhật status
        self._system_status[system_name] = {
            "status": "registered",
            "timestamp": datetime.now().isoformat()
        }
        
        self.logger.info(f"✅ System registered: {system_name}")
        return True
    
    def get_systems(self) -> List[str]:
        """Get list of registered systems"""
        return list(self.systems.keys())
    
    def get_system_status(self, system_name: str) -> Optional[Dict]:
        """Get status of a specific system"""
        return self._system_status.get(system_name)
    
    def get_message_history(self, limit: int = 10) -> List[Dict]:
        """Get message history"""
        return self._message_history[-limit:]
    
    def broadcast(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Broadcast message to all systems"""
        results = {}
        for system in self._connected_systems:
            results[system] = self.send_message(system, message)
        
        return {
            "status": "broadcast",
            "systems": len(results),
            "results": results,
            "timestamp": datetime.now().isoformat()
        }
