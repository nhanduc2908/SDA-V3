# ============================================================
# test_login.py - KIỂM TRA QUÁ TRÌNH ĐĂNG NHẬP
# ============================================================

import os
import sys
import json
import hashlib
from pathlib import Path

print("=" * 60)
print("KIỂM TRA QUÁ TRÌNH ĐĂNG NHẬP SDA")
print("=" * 60)

# ============================================================
# BƯỚC 1: KIỂM TRA FILE USERS.JSON
# ============================================================

print("\n--- BƯỚC 1: KIỂM TRA FILE USERS.JSON ---")

users_file = Path("users.json")

if not users_file.exists():
    print("❌ Không tìm thấy file users.json!")
    sys.exit(1)
else:
    print(f"✅ File users.json tồn tại")

# ============================================================
# BƯỚC 2: ĐỌC VÀ PARSE JSON
# ============================================================

print("\n--- BƯỚC 2: ĐỌC VÀ PARSE JSON ---")

try:
    with open(users_file, 'r', encoding='utf-8-sig') as f:
        users = json.load(f)
    print(f"✅ Đọc thành công: {len(users)} tài khoản")
except json.JSONDecodeError as e:
    print(f"❌ Lỗi parse JSON: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Lỗi đọc file: {e}")
    sys.exit(1)

# ============================================================
# BƯỚC 3: KIỂM TRA TÀI KHOẢN DEMO
# ============================================================

print("\n--- BƯỚC 3: KIỂM TRA TÀI KHOẢN DEMO ---")

demo_accounts = [
    "demo_superadmin",
    "demo_sysadmin", 
    "demo_secadmin",
    "demo_dba",
    "demo_opsmanager",
    "demo_teamleader",
    "demo_analyst",
    "demo_operator",
    "demo_user",
    "demo_guest"
]

for username in demo_accounts:
    if username in users:
        info = users[username]
        print(f"  ✅ {username} - {info.get('role', 'N/A')}")
    else:
        print(f"  ❌ {username} - KHÔNG TÌM THẤY")

# ============================================================
# BƯỚC 4: KIỂM TRA PASSWORD
# ============================================================

print("\n--- BƯỚC 4: KIỂM TRA PASSWORD ---")

def get_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

demo_hash = get_hash("demo123")
admin_hash = get_hash("admin123")

print(f"🔑 Hash demo123: {demo_hash[:16]}...")
print(f"🔑 Hash admin123: {admin_hash[:16]}...")

test_cases = [
    ("demo_superadmin", "demo123", demo_hash),
    ("demo_sysadmin", "demo123", demo_hash),
    ("demo_secadmin", "demo123", demo_hash),
    ("superadmin", "admin123", admin_hash),
    ("sysadmin", "admin123", admin_hash),
]

print("\n🔍 KIỂM TRA PASSWORD:")
for username, password, expected_hash in test_cases:
    if username in users:
        stored_hash = users[username]["password"]
        if stored_hash == expected_hash:
            print(f"  ✅ {username}: PASSWORD ĐÚNG")
        else:
            print(f"  ❌ {username}: PASSWORD SAI!")
            print(f"     Lưu: {stored_hash[:16]}...")
            print(f"     Đúng: {expected_hash[:16]}...")
    else:
        print(f"  ❌ {username}: KHÔNG TÌM THẤY")

# ============================================================
# BƯỚC 5: SIMULATE ĐĂNG NHẬP
# ============================================================

print("\n--- BƯỚC 5: SIMULATE ĐĂNG NHẬP ---")

def simulate_login(username, password):
    print(f"\n🔑 ĐĂNG NHẬP: {username}")
    print("-" * 40)
    
    # Kiểm tra username
    if username not in users:
        print("❌ Sai tên đăng nhập!")
        return False
    
    print(f"✅ Tìm thấy username: {username}")
    
    # Kiểm tra password
    user_info = users[username]
    stored_hash = user_info["password"]
    input_hash = get_hash(password)
    
    print(f"🔑 Password nhập: {password}")
    print(f"🔐 Hash nhập: {input_hash[:16]}...")
    print(f"🔐 Hash lưu: {stored_hash[:16]}...")
    
    if input_hash == stored_hash:
        print("✅ Mật khẩu ĐÚNG!")
        print(f"👤 {user_info.get('fullname', 'N/A')}")
        print(f"🎭 Role: {user_info.get('role', 'N/A')}")
        print(f"📌 Active: {user_info.get('active', True)}")
        return True
    else:
        print("❌ Mật khẩu SAI!")
        return False

# Test với demo_superadmin
print("\n" + "=" * 60)
print("🎯 TEST ĐĂNG NHẬP VỚI DEMO_SUPERADMIN")
print("=" * 60)

simulate_login("demo_superadmin", "demo123")

# Test với các tài khoản khác
print("\n" + "=" * 60)
print("🎯 TEST TẤT CẢ TÀI KHOẢN DEMO")
print("=" * 60)

success = 0
fail = 0

for username in demo_accounts:
    if simulate_login(username, "demo123"):
        success += 1
    else:
        fail += 1

print("\n" + "=" * 60)
print("📊 KẾT QUẢ:")
print(f"   ✅ Thành công: {success}")
print(f"   ❌ Thất bại: {fail}")
print("=" * 60)

# ============================================================
# BƯỚC 6: KẾT LUẬN
# ============================================================

print("\n--- BƯỚC 6: KẾT LUẬN ---")

if fail == 0:
    print("✅ TẤT CẢ TÀI KHOẢN DEMO HOẠT ĐỘNG TỐT!")
    print("\n🚀 Hệ thống sẵn sàng chạy!")
    print("   python main.py")
else:
    print(f"❌ CÓ {fail} TÀI KHOẢN BỊ LỖI!")
    print("\n⚠️ Cần kiểm tra lại users.json")

print("\nPress Enter to exit...")
input()