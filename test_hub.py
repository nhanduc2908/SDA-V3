import importlib
import sys
import os

# Thêm đường dẫn
sys.path.insert(0, os.path.abspath('.'))

try:
    # Import bằng importlib
    hub_module = importlib.import_module('SDA.10_HUB.hub_manager')
    HubManager = getattr(hub_module, 'HubManager')
    h = HubManager()
    print('✅ HUB initialized:', h.initialized)
    print('✅ HUB status:', h.get_status() if hasattr(h, 'get_status') else 'No status method')
except Exception as e:
    print(f'❌ Error: {e}')
    
    # Thử cách khác - đọc trực tiếp
    print('\n📌 CÁCH 2: Đọc trực tiếp file')
    try:
        with open('SDA/10_HUB/hub_manager.py', 'r', encoding='utf-8') as f:
            content = f.read()
            if 'initialized = True' in content:
                print('✅ HUB initialized = True (từ file)')
            else:
                print('⚠️ HUB initialized chưa được set')
    except Exception as e2:
        print(f'❌ Cannot read file: {e2}')
