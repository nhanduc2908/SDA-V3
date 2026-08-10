# test_hub_usage.py
# Test sử dụng HUB

from hub import hub

print("=" * 50)
print("🔍 TEST HUB USAGE")
print("=" * 50)
print()

# 1. Kiểm tra status
print("📊 1. HUB Status:")
status = hub.get_status()
print(f"   {status}")
print()

# 2. Gửi message
print("📨 2. Send Message:")
result = hub.send_message('01_APP', {'cmd': 'ping', 'data': 'hello'})
print(f"   {result}")
print()

# 3. Lấy danh sách systems
print("📦 3. Systems List:")
systems = hub.get_systems()
print(f"   Systems: {systems}")
print()

print("=" * 50)
print("✅ Test complete!")
