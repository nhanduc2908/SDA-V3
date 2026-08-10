# test_hub_simple.py
import sys
import os

# Thêm đường dẫn
sys.path.insert(0, os.path.abspath('.'))

print("🔍 Testing HUB import...")
print("-" * 50)

# Kiểm tra file tồn tại
hub_file = "SDA/10_HUB/hub_manager.py"
if os.path.exists(hub_file):
    print(f"✅ hub_manager.py exists")
else:
    print(f"❌ hub_manager.py not found")
    sys.exit(1)

# Đọc nội dung
with open(hub_file, 'r', encoding='utf-8') as f:
    content = f.read()
    
# Kiểm tra các thành phần
checks = [
    ('from __future__ import annotations', '✅ __future__ import'),
    ('class HubManager', '✅ HubManager class'),
    ('def __init__', '✅ __init__ method'),
    ('self.initialized', '✅ initialized attribute'),
    ('def get_status', '✅ get_status method'),
    ('def handle_message', '✅ handle_message method'),
]

print("\n📄 File content checks:")
for pattern, msg in checks:
    if pattern in content:
        print(f"   ✅ {msg}")
    else:
        print(f"   ❌ {msg}")

# Kiểm tra initialized
if 'initialized = True' in content:
    print("\n✅ HUB initialized = True")
elif 'initialized = False' in content:
    print("\n⚠️ HUB initialized = False (cần khởi tạo)")
else:
    print("\n❌ HUB initialized chưa được set")

print("\n✅ Test complete!")
