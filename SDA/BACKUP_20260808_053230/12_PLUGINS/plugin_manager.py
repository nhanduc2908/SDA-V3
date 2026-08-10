\"\"\"
PLUGIN MANAGER - Quản lý plugin
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json
import os
import importlib
import sys


class PluginManager:
    \"\"\"Quản lý plugin\"\"\"
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = False
        self._plugins = {}
        self._hooks = {}
        self._active_plugins = {}
        self.logger = logging.getLogger(__name__)
        self._config = {}
        
        self._load_config()
    
    def _load_config(self):
        \"\"\"Load configuration\"\"\"
        self._config = {
            'plugin_dir': 'plugins/',
            'temp_dir': 'temp/',
            'max_plugin_size': 50 * 1024 * 1024,
            'allowed_plugins': [],
            'disabled_plugins': []
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            self._load_plugins()
            self._load_hooks()
            self._load_default_plugins()
            self._initialized = True
            self.logger.info(\"PluginManager initialized successfully\")
            return True
        except Exception as e:
            self.logger.error(f\"Failed to initialize PluginManager: {e}\")
            return False
    
    def _load_default_plugins(self):
        \"\"\"Load default plugins\"\"\"
        default_plugins = [
            {
                'name': 'Export Plugin',
                'code': 'export_plugin',
                'version': '1.0.0',
                'author': 'SDA Team',
                'description': 'Plugin xuất dữ liệu',
                'created_by': 'system',
                'hooks': ['before_export', 'after_export', 'export_data']
            },
            {
                'name': 'Import Plugin',
                'code': 'import_plugin',
                'version': '1.0.0',
                'author': 'SDA Team',
                'description': 'Plugin nhập dữ liệu',
                'created_by': 'system',
                'hooks': ['before_import', 'after_import', 'validate_data']
            },
            {
                'name': 'Report Plugin',
                'code': 'report_plugin',
                'version': '1.0.0',
                'author': 'SDA Team',
                'description': 'Plugin báo cáo',
                'created_by': 'system',
                'hooks': ['generate_report', 'format_report', 'send_report']
            },
            {
                'name': 'Notification Plugin',
                'code': 'notification_plugin',
                'version': '1.0.0',
                'author': 'SDA Team',
                'description': 'Plugin thông báo',
                'created_by': 'system',
                'hooks': ['send_notification', 'send_email', 'send_sms']
            }
        ]
        
        for plugin_data in default_plugins:
            existing = self.get_plugin_by_code(plugin_data['code'])
            if not existing:
                self.install_plugin(plugin_data)
    
    def _load_plugins(self):
        \"\"\"Load plugins from storage\"\"\"
        try:
            if os.path.exists('plugins.json'):
                with open('plugins.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._plugins = data.get('plugins', {})
        except Exception as e:
            self.logger.warning(f\"Could not load plugins: {e}\")
    
    def _save_plugins(self):
        \"\"\"Save plugins to storage\"\"\"
        try:
            with open('plugins.json', 'w', encoding='utf-8') as f:
                json.dump({'plugins': self._plugins}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f\"Failed to save plugins: {e}\")
    
    def _load_hooks(self):
        \"\"\"Load hooks from storage\"\"\"
        try:
            if os.path.exists('hooks.json'):
                with open('hooks.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._hooks = data.get('hooks', {})
        except Exception as e:
            self.logger.warning(f\"Could not load hooks: {e}\")
    
    def _save_hooks(self):
        \"\"\"Save hooks to storage\"\"\"
        try:
            with open('hooks.json', 'w', encoding='utf-8') as f:
                json.dump({'hooks': self._hooks}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f\"Failed to save hooks: {e}\")
    
    def install_plugin(self, data: Dict) -> Dict:
        \"\"\"Cài đặt plugin\"\"\"
        from .models.plugin import Plugin
        
        try:
            # Check if code exists
            existing = self.get_plugin_by_code(data.get('code'))
            if existing:
                return {'error': f\"Plugin code '{data.get('code')}' already exists\"}
            
            plugin = Plugin(**data)
            plugin.is_installed = True
            plugin.installed_at = datetime.now()
            plugin.status = 'inactive'
            
            self._plugins[plugin.id] = plugin.dict()
            self._save_plugins()
            
            # Register hooks
            if plugin.hooks:
                for hook in plugin.hooks:
                    self.register_hook(plugin.id, plugin.code, hook)
            
            self.logger.info(f\"Plugin installed: {plugin.id} - {plugin.name}\")
            return plugin.dict()
            
        except Exception as e:
            self.logger.error(f\"Failed to install plugin: {e}\")
            return {'error': str(e)}
    
    def activate_plugin(self, plugin_id: str) -> Dict:
        \"\"\"Kích hoạt plugin\"\"\"
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return {'error': 'Plugin not found'}
        
        try:
            plugin['is_active'] = True
            plugin['status'] = 'active'
            plugin['activated_at'] = datetime.now().isoformat()
            
            # Load plugin module
            if plugin.get('entry_point'):
                self._load_plugin_module(plugin)
            
            self._save_plugins()
            self.logger.info(f\"Plugin activated: {plugin_id}\")
            
            return {'success': True, 'plugin_id': plugin_id}
            
        except Exception as e:
            plugin['status'] = 'error'
            self._save_plugins()
            self.logger.error(f\"Failed to activate plugin: {e}\")
            return {'error': str(e)}
    
    def deactivate_plugin(self, plugin_id: str) -> Dict:
        \"\"\"Hủy kích hoạt plugin\"\"\"
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return {'error': 'Plugin not found'}
        
        try:
            plugin['is_active'] = False
            plugin['status'] = 'inactive'
            
            self._save_plugins()
            self.logger.info(f\"Plugin deactivated: {plugin_id}\")
            
            return {'success': True, 'plugin_id': plugin_id}
            
        except Exception as e:
            self.logger.error(f\"Failed to deactivate plugin: {e}\")
            return {'error': str(e)}
    
    def uninstall_plugin(self, plugin_id: str) -> Dict:
        \"\"\"Gỡ cài đặt plugin\"\"\"
        plugin = self._plugins.get(plugin_id)
        if not plugin:
            return {'error': 'Plugin not found'}
        
        try:
            # Remove hooks
            for hook_name, hook_data in list(self._hooks.items()):
                if hook_data.get('plugin_id') == plugin_id:
                    del self._hooks[hook_name]
            
            # Remove plugin
            del self._plugins[plugin_id]
            self._save_plugins()
            self._save_hooks()
            
            self.logger.info(f\"Plugin uninstalled: {plugin_id}\")
            return {'success': True}
            
        except Exception as e:
            self.logger.error(f\"Failed to uninstall plugin: {e}\")
            return {'error': str(e)}
    
    def _load_plugin_module(self, plugin: Dict):
        \"\"\"Load plugin module\"\"\"
        try:
            entry_point = plugin.get('entry_point')
            if entry_point:
                # Add plugin path to sys.path
                plugin_path = plugin.get('path')
                if plugin_path and plugin_path not in sys.path:
                    sys.path.append(plugin_path)
                
                # Import module
                module = importlib.import_module(entry_point)
                self._active_plugins[plugin['id']] = module
                
        except Exception as e:
            self.logger.error(f\"Failed to load plugin module: {e}\")
            raise
    
    def register_hook(self, plugin_id: str, plugin_code: str, hook_name: str) -> bool:
        \"\"\"Đăng ký hook\"\"\"
        from .models.plugin_hook import PluginHook
        
        try:
            hook = PluginHook(
                name=hook_name,
                plugin_id=plugin_id,
                plugin_code=plugin_code,
                hook_type='filter'
            )
            
            if hook_name not in self._hooks:
                self._hooks[hook_name] = []
            
            self._hooks[hook_name].append(hook.dict())
            self._save_hooks()
            
            self.logger.info(f\"Hook registered: {hook_name} for plugin {plugin_code}\")
            return True
            
        except Exception as e:
            self.logger.error(f\"Failed to register hook: {e}\")
            return False
    
    def execute_hook(self, hook_name: str, data: Any) -> Any:
        \"\"\"Thực thi hook\"\"\"
        hook_data = self._hooks.get(hook_name, [])
        
        if not hook_data:
            return data
        
        result = data
        
        # Sort by priority
        hook_data.sort(key=lambda x: x.get('priority', 10))
        
        for hook in hook_data:
            if not hook.get('is_active'):
                continue
            
            plugin_id = hook.get('plugin_id')
            plugin = self._plugins.get(plugin_id)
            
            if not plugin or not plugin.get('is_active'):
                continue
            
            try:
                # Execute hook
                plugin_module = self._active_plugins.get(plugin_id)
                if plugin_module and hasattr(plugin_module, hook_name):
                    callback = getattr(plugin_module, hook_name)
                    if callable(callback):
                        result = callback(result, **hook.get('kwargs', {}))
                
                # Update usage
                plugin['usage_count'] = plugin.get('usage_count', 0) + 1
                self._save_plugins()
                
            except Exception as e:
                self.logger.error(f\"Hook execution failed: {hook_name} - {e}\")
                plugin['error_count'] = plugin.get('error_count', 0) + 1
                self._save_plugins()
        
        return result
    
    def get_plugin(self, plugin_id: str) -> Optional[Dict]:
        \"\"\"Lấy plugin\"\"\"
        return self._plugins.get(plugin_id)
    
    def get_plugin_by_code(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy plugin theo code\"\"\"
        for plugin in self._plugins.values():
            if plugin.get('code') == code:
                return plugin
        return None
    
    def get_all_plugins(self, status: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả plugins\"\"\"
        plugins = list(self._plugins.values())
        if status:
            plugins = [p for p in plugins if p.get('status') == status]
        return plugins
    
    def get_active_plugins(self) -> List[Dict]:
        \"\"\"Lấy plugins đang hoạt động\"\"\"
        return [p for p in self._plugins.values() if p.get('is_active')]
    
    def update_plugin(self, plugin_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật plugin\"\"\"
        if plugin_id not in self._plugins:
            return None
        
        plugin = self._plugins[plugin_id]
        for key, value in data.items():
            if key in plugin:
                plugin[key] = value
        
        plugin['updated_at'] = datetime.now().isoformat()
        self._save_plugins()
        self.logger.info(f\"Plugin updated: {plugin_id}\")
        return plugin
    
    def get_hooks(self, plugin_id: str = None) -> Dict:
        \"\"\"Lấy hooks\"\"\"
        if plugin_id:
            hooks = {}
            for name, hook_list in self._hooks.items():
                filtered = [h for h in hook_list if h.get('plugin_id') == plugin_id]
                if filtered:
                    hooks[name] = filtered
            return hooks
        return self._hooks
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        plugins = self._plugins.values()
        
        return {
            'total_plugins': len(plugins),
            'active_plugins': len([p for p in plugins if p.get('is_active')]),
            'inactive_plugins': len([p for p in plugins if not p.get('is_active')]),
            'error_plugins': len([p for p in plugins if p.get('status') == 'error']),
            'total_hooks': sum(len(h) for h in self._hooks.values()),
            'total_usage': sum(p.get('usage_count', 0) for p in plugins)
        }
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'plugins_count': len(self._plugins),
            'active_count': len([p for p in self._plugins.values() if p.get('is_active')]),
            'hooks_count': len(self._hooks),
            'timestamp': datetime.now().isoformat()
        }
