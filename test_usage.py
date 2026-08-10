from hub import hub
import json

print("=" * 50)
print("🚀 HUB USAGE EXAMPLE")
print("=" * 50)
print()

# 1. Đăng ký hệ thống
print("📌 1. Register systems:")
hub.register_system('01_APP', {'name': 'Application Core', 'type': 'core'})
hub.register_system('02_API', {'name': 'API Gateway', 'type': 'core'})
hub.register_system('03_AUTH', {'name': 'Authentication', 'type': 'security'})
print("   ✅ Systems registered")
print()

# 2. Lấy danh sách systems
print("📌 2. Systems list:")
systems = hub.get_systems()
print(f"   Systems: {systems}")
print(f"   Total: {len(systems)}")
print()

# 3. Gửi message
print("📌 3. Send message:")
result = hub.send_message('01_APP', {
    'cmd': 'ping',
    'data': 'hello from HUB'
})
print(f"   Result: {json.dumps(result, indent=2)}")
print()

# 4. Broadcast
print("📌 4. Broadcast:")
result = hub.broadcast({'cmd': 'health_check'})
print(f"   Broadcast to {result.get('systems', 0)} systems")
print()

# 5. Kiểm tra status
print("📌 5. HUB Status:")
status = hub.get_status()
print(f"   Connected: {status.get('connected', False)}")
print(f"   Is Fallback: {status.get('is_fallback', False)}")
print()

print("=" * 50)
print("✅ All done!")
