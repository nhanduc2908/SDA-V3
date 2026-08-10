import json
import hashlib

print("=" * 50)
print("KIỂM TRA TÀI KHOẢN SDA")
print("=" * 50)

try:
    with open("users.json", "r", encoding="utf-8-sig") as f:
        users = json.load(f)
    
    print(f"\n✅ Tổng tài khoản: {len(users)}")
    
    print("\n🎯 DEMO ACCOUNTS (demo123):")
    for u, info in users.items():
        if info.get("is_demo"):
            print(f"   {u} - {info.get('role')}")
    
    print("\n🔑 OFFICIAL ACCOUNTS (admin123):")
    for u, info in users.items():
        if not info.get("is_demo"):
            print(f"   {u} - {info.get('role')}")
    
    print("\n" + "=" * 50)
    print("💡 HƯỚNG DẪN ĐĂNG NHẬP:")
    print("   Username: demo_secadmin")
    print("   Password: demo123")
    print("=" * 50)
    
except Exception as e:
    print(f"❌ Lỗi: {e}")