# hub.py
# HUB Wrapper - Singleton pattern

import sys
import os
import importlib
from datetime import datetime
from typing import Dict, Any, List, Optional

class HUB:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """Initialize HUB connection"""
        try:
            # Add current path to sys.path
            current_dir = os.path.abspath('.')
            if current_dir not in sys.path:
                sys.path.insert(0, current_dir)
            
            # Import HUB Manager
            hub_module = importlib.import_module('SDA.10_HUB.hub_manager')
            HubManager = getattr(hub_module, 'HubManager')
            
            # Initialize
            self.hub = HubManager()
            self.connected = True
            self._is_fallback = False
            print("   ✅ HUB connected successfully!")
            
        except Exception as e:
            print(f"   ⚠️ HUB import failed: {e}")
            print("   📌 Using fallback HUB...")
            self._create_fallback()
    
    def _create_fallback(self):
        """Create fallback HUB if import fails"""
        class FallbackHUB:
            def __init__(self):
                self.initialized = True
                self.systems = {}
                self._system_status = {}
                self._message_history = []
                self.name = "FallbackHUB"
                self.status = "running"
            
            def get_status(self):
                return {
                    "initialized": True,
                    "status": "fallback",
                    "systems": len(self.systems),
                    "timestamp": datetime.now().isoformat(),
                    "version": "1.0.0-fallback"
                }
            
            def handle_message(self, message):
                self._message_history.append(message)
                return {
                    "status": "received",
                    "timestamp": datetime.now().isoformat(),
                    "processed": True
                }
            
            def send_message(self, target, payload):
                msg = {
                    "id": f"msg_{target}",
                    "target": target,
                    "payload": payload,
                    "timestamp": datetime.now().isoformat()
                }
                self._message_history.append(msg)
                return {
                    "status": "sent",
                    "target": target,
                    "timestamp": datetime.now().isoformat()
                }
            
            def register_system(self, system_name, system_info=None):
                if system_info is None:
                    system_info = {}
                self.systems[system_name] = system_info
                self._system_status[system_name] = {
                    "status": "registered",
                    "timestamp": datetime.now().isoformat()
                }
                return True
            
            def get_systems(self):
                return list(self.systems.keys())
            
            def get_system_status(self, system_name):
                return self._system_status.get(system_name)
            
            def broadcast(self, message):
                results = {}
                for system in self.get_systems():
                    results[system] = self.send_message(system, message)
                return {
                    "status": "broadcast",
                    "systems": len(results),
                    "results": results,
                    "timestamp": datetime.now().isoformat()
                }
        
        self.hub = FallbackHUB()
        self.connected = True
        self._is_fallback = True
        print("   ✅ Using fallback HUB")
    
    def get_status(self) -> Dict[str, Any]:
        """Get HUB status"""
        if not self.connected or self.hub is None:
            return {'connected': False, 'status': 'disconnected'}
        try:
            status = self.hub.get_status()
            return {
                'connected': True,
                'is_fallback': getattr(self, '_is_fallback', False),
                'status': status
            }
        except Exception as e:
            return {'connected': False, 'error': str(e)}
    
    def send_message(self, target: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Send message to target system"""
        if not self.connected or self.hub is None:
            return {'error': 'HUB not connected', 'status': 'failed'}
        try:
            return self.hub.send_message(target, payload)
        except Exception as e:
            return {'error': str(e), 'status': 'failed'}
    
    def handle_message(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Handle incoming message"""
        if not self.connected or self.hub is None:
            return {'error': 'HUB not connected', 'status': 'failed'}
        try:
            return self.hub.handle_message(message)
        except Exception as e:
            return {'error': str(e), 'status': 'failed'}
    
    def register_system(self, system_name: str, system_info: Dict[str, Any] = None) -> bool:
        """Register a system with HUB"""
        if not self.connected or self.hub is None:
            return False
        try:
            return self.hub.register_system(system_name, system_info)
        except Exception as e:
            print(f"   ❌ Register failed: {e}")
            return False
    
    def get_systems(self) -> List[str]:
        """Get list of registered systems"""
        if not self.connected or self.hub is None:
            return []
        try:
            return self.hub.get_systems()
        except:
            return []
    
    def get_system_status(self, system_name: str) -> Optional[Dict]:
        """Get status of a specific system"""
        if not self.connected or self.hub is None:
            return None
        try:
            if hasattr(self.hub, 'get_system_status'):
                return self.hub.get_system_status(system_name)
            return None
        except:
            return None
    
    def broadcast(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Broadcast message to all systems"""
        if not self.connected or self.hub is None:
            return {'error': 'HUB not connected', 'status': 'failed'}
        try:
            if hasattr(self.hub, 'broadcast'):
                return self.hub.broadcast(message)
            # Fallback: send to each system
            results = {}
            for system in self.get_systems():
                results[system] = self.send_message(system, message)
            return {
                'status': 'broadcast',
                'systems': len(results),
                'results': results,
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {'error': str(e), 'status': 'failed'}

# Singleton instance
hub = HUB()

__all__ = ['hub', 'HUB']
