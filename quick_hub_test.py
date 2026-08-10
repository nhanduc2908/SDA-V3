# quick_hub_test.py
# Kiểm tra nhanh HUB

from hub import hub

print("🔍 Quick HUB Test")
print("-" * 30)

# Kiểm tra status
status = hub.get_status()
print(f"📊 HUB Status: {status}")

# Lấy danh sách systems
systems = hub.get_systems()
print(f"📦 Systems: {systems}")

# Gửi test message
result = hub.send_message('01_APP', {'test': 'hello'})
print(f"📨 Send message: {result}")

print("✅ Done!")
