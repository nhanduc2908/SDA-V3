# test_bom_fix.py - Kiểm tra sau khi sửa BOM
import json
import hashlib

print("=" * 50)
print("KIEM TRA USERS.JSON SAU KHI SUA BOM")
print("=" * 50)

try:
    # Đọc file với utf-8-sig (xử lý BOM)
    with open("users.json", "r", encoding="utf-8-sig") as f:
        users = json.load(f)
    
    print(f"\n✅ Đọc thành công! Số tài khoản: {len(users)}")
    
    # Kiểm tra demo_secadmin
    if "demo_secadmin" in users:
        info = users["demo_secadmin"]
        print(f"\n✅ Tìm thấy demo_secadmin:")
        print(f"   Fullname: {info.get('fullname')}")
        print(f"   Role: {info.get('role')}")
        print(f"   Active: {info.get('active')}")
        
        # Kiểm tra password
        test_pass = "demo123"
        test_hash = hashlib.sha256(test_pass.encode()).hexdigest()
        
        if test_hash == info["password"]:
            print(f"\n✅ Password demo123 DUNG!")
        else:
            print(f"\n❌ Password demo123 SAI!")
    else:
        print("\n❌ Khong tim thay demo_secadmin!")
        
except Exception as e:
    print(f"\n❌ Loi: {e}")
    print("   Thu dung encoding='utf-8'")

input("\nPress Enter to exit...")