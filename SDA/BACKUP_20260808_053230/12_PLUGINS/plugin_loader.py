\"\"\"
PLUGIN LOADER - Loader plugin
\"\"\"

from typing import Dict, Any, Optional, List
import logging
import os
import sys
import importlib
from pathlib import Path


class PluginLoader:
    \"\"\"Loader plugin\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._loaded = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._loaded = {}
        self._initialized = True
        self.logger.info(\"PluginLoader initialized\")
        return True
    
    def load_plugin(self, plugin_path: str, entry_point: str) -> Optional[Dict]:
        \"\"\"Load plugin\"\"\"
        try:
            # Add plugin path to sys.path
            if plugin_path not in sys.path:
                sys.path.append(plugin_path)
            
            # Import module
            module = importlib.import_module(entry_point)
            
            # Get plugin info
            plugin_info = {
                'path': plugin_path,
                'entry_point': entry_point,
                'module': module,
                'loaded_at': datetime.now().isoformat()
            }
            
            # Get plugin metadata if available
            if hasattr(module, 'PLUGIN_INFO'):
                plugin_info.update(module.PLUGIN_INFO)
            
            self._loaded[entry_point] = plugin_info
            self.logger.info(f\"Plugin loaded: {entry_point}\")
            
            return plugin_info
            
        except Exception as e:
            self.logger.error(f\"Failed to load plugin: {e}\")
            return None
    
    def unload_plugin(self, entry_point: str) -> bool:
        \"\"\"Unload plugin\"\"\"
        if entry_point in self._loaded:
            del self._loaded[entry_point]
            self.logger.info(f\"Plugin unloaded: {entry_point}\")
            return True
        return False
    
    def reload_plugin(self, entry_point: str) -> Optional[Dict]:
        \"\"\"Reload plugin\"\"\"
        plugin = self._loaded.get(entry_point)
        if not plugin:
            return None
        
        try:
            # Reload module
            module = importlib.reload(plugin['module'])
            plugin['module'] = module
            plugin['loaded_at'] = datetime.now().isoformat()
            
            self.logger.info(f\"Plugin reloaded: {entry_point}\")
            return plugin
            
        except Exception as e:
            self.logger.error(f\"Failed to reload plugin: {e}\")
            return None
    
    def get_loaded_plugins(self) -> Dict:
        \"\"\"Lấy plugins đã load\"\"\"
        return self._loaded
    
    def is_loaded(self, entry_point: str) -> bool:
        \"\"\"Kiểm tra plugin đã load\"\"\"
        return entry_point in self._loaded
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'loaded_count': len(self._loaded),
            'timestamp': datetime.now().isoformat()
        }
