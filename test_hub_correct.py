# test_hub_correct.py
# Test HUB import đúng cách

import sys
import os
import importlib

# Thêm đường dẫn hiện tại vào sys.path
sys.path.insert(0, os.path.abspath('.'))

print("🔍 Testing HUB import...")
print("=" * 50)
print("")

# ============================================
# CÁCH 1: SỬ DỤNG IMPORTLIB (ĐÚNG)
# ============================================
print("📌 CÁCH 1: Sử dụng importlib (Khuyến nghị)")
print("-" * 40)

try:
    # Import module bằng importlib
    hub_module = importlib.import_module('SDA.10_HUB.hub_manager')
    HubManager = getattr(hub_module, 'HubManager')
    
    # Khởi tạo HUB
    h = HubManager()
    print(f"   ✅ HUB imported successfully!")
    print(f"   ✅ HUB initialized: {h.initialized}")
    
    # Kiểm tra các method
    if hasattr(h, 'get_status'):
        status = h.get_status()
        print(f"   ✅ get_status(): {status}")
    
    if hasattr(h, 'handle_message'):
        result = h.handle_message({'id': 'test_001', 'cmd': 'ping'})
        print(f"   ✅ handle_message(): {result}")
    
    print("   ✅ HUB is ready to use!")
    
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("")

# ============================================
# CÁCH 2: SỬ DỤNG WRAPPER
# ============================================
print("📌 CÁCH 2: Sử dụng HUB wrapper")
print("-" * 40)

try:
    # Import wrapper
    from hub import hub
    print(f"   ✅ HUB wrapper imported!")
    
    # Kiểm tra status
    status = hub.get_status()
    print(f"   ✅ HUB status: {status}")
    
    print("   ✅ HUB wrapper is ready!")
    
except Exception as e:
    print(f"   ❌ Error: {e}")

print("")

# ============================================
# CÁCH 3: KIỂM TRA FILE TRỰC TIẾP
# ============================================
print("📌 CÁCH 3: Kiểm tra file trực tiếp")
print("-" * 40)

hub_file = "SDA/10_HUB/hub_manager.py"
if os.path.exists(hub_file):
    with open(hub_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = {
        'from __future__ import annotations': '__future__',
        'class HubManager': 'HubManager class',
        'def __init__': '__init__ method',
        'self.initialized': 'initialized attribute',
        'def get_status': 'get_status method',
        'def handle_message': 'handle_message method',
        'from .models import HubMessage': 'HubMessage import',
    }
    
    print("   File checks:")
    for pattern, name in checks.items():
        if pattern in content:
            print(f"      ✅ {name}")
        else:
            print(f"      ❌ {name}")
    
    # Kiểm tra initialized
    if 'initialized = True' in content:
        print("   ✅ HUB initialized = True")
    else:
        print("   ⚠️ HUB initialized = False (cần khởi tạo)")
else:
    print(f"   ❌ File not found: {hub_file}")

print("")
print("=" * 50)
print("✅ Test complete!")
print("")
print("📌 Để sử dụng HUB trong code:")
print("   from hub import hub")
print("   hub.send_message('01_APP', {'cmd': 'test'})")
print("   hub.get_status()")
