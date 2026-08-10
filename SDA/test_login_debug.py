# ============================================================
# test_login_debug.py - Kiểm tra đăng nhập chi tiết
# ============================================================

import os
import sys
import json
import hashlib
from pathlib import Path

def test_login(username, password):
    """Kiểm tra đăng nhập"""
    print(f"\n🔑 KIỂM TRA: {username}")
    print("-" * 40)
    
    # Đọc users.json
    users_file = Path("users.json")
    if not users_file.exists():
        print("❌ Không tìm thấy users.json")
        return False
    
    try:
        with open(users_file, 'r', encoding='utf-8') as f:
            users = json.load(f)
        
        print(f"📁 Đã đọc users.json - {len(users)} tài khoản")
        
        # Kiểm tra username
        if username not in users:
            print(f"❌ Không tìm thấy username: {username}")
            print("   Các username có sẵn:")
            for u in users.keys():
                print(f"     - {u}")
            return False
        
        print(f"✅ Tìm thấy username: {username}")
        
        # Kiểm tra password
        user_info = users[username]
        stored_hash = user_info["password"]
        
        # Hash password nhập vào
        hashed = hashlib.sha256(password.encode()).hexdigest()
        
        print(f"🔑 Password nhập: {password}")
        print(f"🔐 Hash nhập: {hashed[:16]}...")
        print(f"🔐 Hash lưu: {stored_hash[:16]}...")
        
        if hashed == stored_hash:
            print("✅ Mật khẩu ĐÚNG!")
            print(f"👤 Fullname: {user_info.get('fullname', 'N/A')}")
            print(f"🎭 Role: {user_info.get('role', 'N/A')}")
            print(f"📌 Active: {user_info.get('active', True)}")
            print(f"🎯 Demo: {user_info.get('is_demo', False)}")
            return True
        else:
            print("❌ Mật khẩu SAI!")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def main():
    print("=" * 50)
    print("KIỂM TRA ĐĂNG NHẬP CHI TIẾT")
    print("=" * 50)
    
    # Kiểm tra các tài khoản demo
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
    
    print("\n📋 KIỂM TRA TẤT CẢ TÀI KHOẢN DEMO:")
    print("=" * 50)
    
    success = 0
    fail = 0
    
    for username in demo_accounts:
        result = test_login(username, "demo123")
        if result:
            success += 1
        else:
            fail += 1
    
    print("\n" + "=" * 50)
    print("📊 KẾT QUẢ:")
    print(f"   ✅ Thành công: {success}")
    print(f"   ❌ Thất bại: {fail}")
    print("=" * 50)
    
    # Kiểm tra riêng demo_secadmin
    print("\n🔍 KIỂM TRA CHI TIẾT DEMO_SECADMIN:")
    print("=" * 50)
    
    try:
        with open("users.json", 'r', encoding='utf-8') as f:
            users = json.load(f)
        
        if "demo_secadmin" in users:
            info = users["demo_secadmin"]
            print(f"✅ Username: demo_secadmin")
            print(f"   Fullname: {info.get('fullname', 'N/A')}")
            print(f"   Role: {info.get('role', 'N/A')}")
            print(f"   Active: {info.get('active', True)}")
            print(f"   Is Demo: {info.get('is_demo', False)}")
            print(f"   Password Hash: {info['password'][:16]}...")
            print(f"\n💡 Hãy dùng: demo_secadmin / demo123")
        else:
            print("❌ Không tìm thấy demo_secadmin trong users.json!")
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
