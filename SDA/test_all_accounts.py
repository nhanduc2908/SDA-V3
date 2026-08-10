# test_all_accounts.py - Kiểm tra tất cả tài khoản
import json
import hashlib

print("=" * 60)
print("KIỂM TRA TẤT CẢ TÀI KHOẢN SDA")
print("=" * 60)

try:
    # Đọc file với utf-8-sig
    with open("users.json", "r", encoding="utf-8-sig") as f:
        users = json.load(f)
    
    print(f"\n📁 Tổng số tài khoản: {len(users)}")
    print("\n" + "=" * 60)
    
    # Kiểm tra từng tài khoản DEMO
    print("\n🎯 TÀI KHOẢN DEMO (password: demo123):")
    print("-" * 50)
    print(f"{'Username':<20} {'Role':<20} {'Status':<10}")
    print("-" * 50)
    
    demo_pass = "demo123"
    demo_hash = hashlib.sha256(demo_pass.encode()).hexdigest()
    
    demo_count = 0
    for username, info in users.items():
        if info.get("is_demo", False):
            demo_count += 1
            if info["password"] == demo_hash:
                status = "✅ OK"
            else:
                status = "❌ FAIL"
            print(f"{username:<20} {info.get('role', ''):<20} {status:<10}")
    
    print("-" * 50)
    print(f"Tổng demo: {demo_count}")
    
    # Kiểm tra từng tài khoản OFFICIAL
    print("\n🔑 TÀI KHOẢN OFFICIAL (password: admin123):")
    print("-" * 50)
    print(f"{'Username':<20} {'Role':<20} {'Status':<10}")
    print("-" * 50)
    
    admin_pass = "admin123"
    admin_hash = hashlib.sha256(admin_pass.encode()).hexdigest()
    
    official_count = 0
    for username, info in users.items():
        if not info.get("is_demo", False):
            official_count += 1
            if info["password"] == admin_hash:
                status = "✅ OK"
            else:
                status = "❌ FAIL"
            print(f"{username:<20} {info.get('role', ''):<20} {status:<10}")
    
    print("-" * 50)
    print(f"Tổng official: {official_count}")
    
    print("\n" + "=" * 60)
    print(f"📊 TỔNG KẾT: {demo_count + official_count} tài khoản")
    
    # Kiểm tra riêng demo_analyst
    print("\n" + "=" * 60)
    print("🔍 KIỂM TRA DEMO_ANALYST:")
    print("-" * 50)
    
    if "demo_analyst" in users:
        info = users["demo_analyst"]
        print(f"✅ Username: demo_analyst")
        print(f"   Fullname: {info.get('fullname', 'N/A')}")
        print(f"   Role: {info.get('role', 'N/A')}")
        print(f"   Active: {info.get('active', True)}")
        
        if info["password"] == demo_hash:
            print(f"   ✅ Password: demo123 (ĐÚNG)")
        else:
            print(f"   ❌ Password: demo123 (SAI)")
            print(f"   Hash lưu: {info['password'][:16]}...")
            print(f"   Hash đúng: {demo_hash[:16]}...")
    else:
        print("❌ Không tìm thấy demo_analyst!")
    
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ LỖI: {e}")

input("\nPress Enter to exit...")