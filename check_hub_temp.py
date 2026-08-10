from hub import hub
import json

print("🔍 Checking HUB status...")
print("-" * 40)

# Get status
status = hub.get_status()
print(f"📊 HUB Status:")
print(json.dumps(status, indent=2))

# Get systems
systems = hub.get_systems()
print(f"\n📦 Systems registered: {len(systems)}")
print(f"   Systems: {systems}")

print("\n✅ HUB check complete!")
