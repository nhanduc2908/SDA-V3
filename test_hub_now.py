from hub import hub
import json

print("🔍 Testing HUB...")
print("-" * 40)

# Get status
status = hub.get_status()
print(f"📊 Status: {json.dumps(status, indent=2)}")

# Send message
result = hub.send_message('01_APP', {'cmd': 'ping', 'data': 'hello'})
print(f"📨 Send: {json.dumps(result, indent=2)}")

# Get systems
systems = hub.get_systems()
print(f"📦 Systems: {systems}")

# Register a system
hub.hub.register_system('01_APP', {'name': 'Application Core', 'status': 'active'})
systems = hub.get_systems()
print(f"📦 Systems after register: {systems}")

print("-" * 40)
print("✅ Test complete!")
