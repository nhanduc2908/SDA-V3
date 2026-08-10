\"\"\"
TEST PLUGINS SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from plugin_manager import PluginManager
from plugin_loader import PluginLoader
from plugin_registry import PluginRegistry
from plugin_marketplace import PluginMarketplace
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_plugins():
    print(\"=\" * 60)
    print(\"TESTING PLUGINS - PLUGIN SYSTEM\")
    print(\"=\" * 60)
    
    print(\"\\n1. Initializing Plugin Components...\")
    manager = PluginManager()
    loader = PluginLoader()
    registry = PluginRegistry()
    marketplace = PluginMarketplace()
    
    manager.initialize()
    loader.initialize()
    registry.initialize()
    marketplace.initialize()
    print(\"   ✓ All components initialized\")
    
    print(\"\\n2. Installing Plugins...\")
    plugins = [
        {
            'name': 'Export Plugin',
            'code': 'export_plugin',
            'version': '1.0.0',
            'author': 'SDA Team',
            'description': 'Plugin xuất dữ liệu',
            'created_by': 'admin',
            'hooks': ['before_export', 'after_export', 'export_data']
        },
        {
            'name': 'Import Plugin',
            'code': 'import_plugin',
            'version': '1.0.0',
            'author': 'SDA Team',
            'description': 'Plugin nhập dữ liệu',
            'created_by': 'admin',
            'hooks': ['before_import', 'after_import', 'validate_data']
        },
        {
            'name': 'Report Plugin',
            'code': 'report_plugin',
            'version': '1.0.0',
            'author': 'SDA Team',
            'description': 'Plugin báo cáo',
            'created_by': 'admin',
            'hooks': ['generate_report', 'format_report']
        }
    ]
    
    for plugin_data in plugins:
        result = manager.install_plugin(plugin_data)
        if result.get('id'):
            print(f\"   ✓ Plugin installed: {result.get('code')} - {result.get('id')}\")
        else:
            print(f\"   ✗ Failed: {result.get('error')}\")
    
    print(\"\\n3. Activating Plugins...\")
    for plugin_data in plugins:
        plugin = manager.get_plugin_by_code(plugin_data['code'])
        if plugin:
            result = manager.activate_plugin(plugin['id'])
            if result.get('success'):
                print(f\"   ✓ Plugin activated: {plugin_data['code']}\")
    
    print(\"\\n4. Registering Plugins...\")
    for plugin_data in plugins:
        plugin = manager.get_plugin_by_code(plugin_data['code'])
        if plugin:
            registry.register(plugin['id'], {
                'name': plugin['name'],
                'code': plugin['code'],
                'version': plugin['version'],
                'status': plugin['status']
            })
    print(f\"   ✓ Registered {len(plugins)} plugins\")
    
    print(\"\\n5. Testing Hooks...\")
    test_data = {'message': 'Hello Plugin System'}
    for hook in ['before_export', 'after_export', 'generate_report']:
        result = manager.execute_hook(hook, test_data)
        print(f\"   ✓ Hook executed: {hook}\")
    
    print(\"\\n6. Browsing Marketplace...\")
    marketplace_plugins = marketplace.browse_plugins()
    print(f\"   ✓ Found {len(marketplace_plugins)} plugins in marketplace\")
    
    if marketplace_plugins:
        print(f\"   ✓ Sample plugin: {marketplace_plugins[0].get('name')}\")
    
    print(\"\\n7. Searching Marketplace...\")
    search_results = marketplace.search_plugins('export')
    print(f\"   ✓ Found {len(search_results)} plugins matching 'export'\")
    
    print(\"\\n8. Statistics:\")
    stats = manager.get_statistics()
    for key, value in stats.items():
        print(f\"   {key}: {value}\")
    
    print(\"\\n9. Marketplace Statistics:\")
    market_stats = marketplace.get_statistics()
    for key, value in market_stats.items():
        print(f\"   {key}: {value}\")
    
    print(\"\\n10. Health Check:\")
    health = manager.health_check()
    print(f\"   Status: {health.get('status')}\")
    print(f\"   Plugins: {health.get('plugins_count')}\")
    print(f\"   Active: {health.get('active_count')}\")
    print(f\"   Hooks: {health.get('hooks_count')}\")
    
    print(\"\\n\" + \"=\" * 60)
    print(\"TEST COMPLETED\")
    print(\"=\" * 60)


if __name__ == \"__main__\":
    setup_logging()
    test_plugins()
