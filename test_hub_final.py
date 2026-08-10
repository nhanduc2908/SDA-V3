# test_hub_final.py
# Test HUB đầy đủ

from hub import hub
import json

print("=" * 50)
print("🧪 HUB FINAL TEST")
print("=" * 50)
print()

# 1. Kiểm tra status
print("📌 1. HUB Status:")
status = hub.get_status()
print(json.dumps(status, indent=2))
print()

# 2. Đăng ký systems
print("📌 2. Register systems:")
systems_to_register = [
    ('01_APP', {'name': 'Application Core', 'type': 'core'}),
    ('02_API', {'name': 'API Gateway', 'type': 'core'}),
    ('03_AUTH', {'name': 'Authentication', 'type': 'security'}),
    ('10_HUB', {'name': 'Integration Hub', 'type': 'core'}),
]

for sys_name, sys_info in systems_to_register:
    result = hub.register_system(sys_name, sys_info)
    print(f"   {sys_name}: {'✅' if result else '❌'}")

print()

# 3. Lấy danh sách systems
print("📌 3. Systems list:")
systems = hub.get_systems()
print(f"   Systems: {systems}")
print(f"   Total: {len(systems)}")
print()

# 4. Gửi message
print("📌 4. Send messages:")
for system in systems[:3]:  # Gửi đến 3 systems đầu
    result = hub.send_message(system, {
        'cmd': 'ping',
        'data': 'hello from HUB',
        'timestamp': __import__('datetime').datetime.now().isoformat()
    })
    print(f"   {system}: {result.get('status', 'unknown')}")

print()

# 5. Broadcast
print("📌 5. Broadcast:")
result = hub.broadcast({'cmd': 'health_check', 'source': 'HUB'})
print(f"   Broadcast result: {json.dumps(result, indent=2)}")
print()

# 6. Get status của từng system
print("📌 6. System status:")
for system in systems:
    status = hub.get_system_status(system)
    print(f"   {system}: {status}")

print()
print("=" * 50)
print("✅ TEST COMPLETE!")
