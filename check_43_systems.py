from hub import hub
import os
import json

print("🔍 Checking 43 systems...")
print("-" * 50)

# Danh sách 43 systems (không tính HUB)
systems_43 = [
    "01_APP", "02_API", "03_AUTH", "04_USER", "05_ORDER",
    "06_PAYMENT", "07_INVENTORY", "08_MOBILE", "09_SHIPPING",
    "11_NOTIFICATION", "12_ANALYTICS", "13_REPORT", "14_LOG", "15_AUDIT",
    "16_CONFIG", "17_SCHEDULER", "18_QUEUE", "19_SESSION", "20_FILE",
    "21_MEDIA", "22_TEMPLATE", "23_WORKFLOW", "24_RULE", "25_PERMISSION",
    "26_ROLE", "27_ORG", "28_MON", "29_NOC", "30_ROC",
    "31_TEAM", "32_PROJECT", "33_TASK", "34_COMMENT", "35_CACHE",
    "36_NTS", "37_BRS", "38_ADMIN", "39_ATTACHMENT", "40_HISTORY",
    "41_BACKUP", "42_RECOVERY", "43_DOCS"
]

# Kiểm tra từng system
ready = 0
partial = 0
empty = 0
missing = 0

print(f"{'System':<15} {'Service':<10} {'Models':<10} {'HUB Methods':<15} {'Status'}")
print("-" * 65)

for code in systems_43:
    folder = f"SDA/{code}"
    has_service = False
    has_models = False
    has_handle = False
    has_status = False
    
    # Kiểm tra file
    if os.path.exists(folder):
        # Service
        service_files = [f for f in os.listdir(folder) if f.endswith('_service.py') and f != '__init__.py']
        if service_files:
            has_service = True
            # Đọc nội dung
            try:
                with open(f"{folder}/{service_files[0]}", 'r', encoding='utf-8') as f:
                    content = f.read()
                    if 'def handle_message' in content:
                        has_handle = True
                    if 'def get_status' in content:
                        has_status = True
            except:
                pass
        
        # Models
        if os.path.exists(f"{folder}/models.py"):
            has_models = True
        
        # Đánh giá
        if has_service and has_models and has_handle and has_status:
            status = "✅ READY"
            ready += 1
        elif has_service and has_models:
            status = "⚠️ PARTIAL"
            partial += 1
        elif has_service or has_models:
            status = "⚠️ PARTIAL"
            partial += 1
        else:
            status = "📁 EMPTY"
            empty += 1
    else:
        status = "❌ MISSING"
        missing += 1
    
    # In kết quả
    srv = "✅" if has_service else "❌"
    mdl = "✅" if has_models else "❌"
    hub_methods = ""
    if has_handle and has_status:
        hub_methods = "✅✅"
    elif has_handle or has_status:
        hub_methods = "⚠️"
    else:
        hub_methods = "❌"
    
    print(f"{code:<15} {srv:<10} {mdl:<10} {hub_methods:<15} {status}")

# Thống kê
print()
print("=" * 65)
print("📊 THỐNG KÊ")
print("-" * 65)
print(f"   ✅ READY (Service + Models + HUB methods): {ready}/43")
print(f"   ⚠️ PARTIAL (Thiếu thành phần): {partial}/43")
print(f"   📁 EMPTY (Chỉ có thư mục): {empty}/43")
print(f"   ❌ MISSING (Chưa tạo): {missing}/43")
print()

# Tỷ lệ
percentage = round((ready / 43) * 100, 1)
print(f"📈 TỶ LỆ HOÀN THÀNH: {percentage}%")

if percentage == 100:
    print("🎉 HOÀN HẢO! Tất cả 43 systems đã sẵn sàng!")
elif percentage >= 80:
    print("👍 TỐT! Cần hoàn thiện thêm vài systems")
elif percentage >= 50:
    print("📈 KHÁ! Cần làm việc thêm để đạt 100%")
else:
    print("🔴 CẦN KHẨN TRƯƠNG! Tỷ lệ thấp")

# Đăng ký với HUB
print()
print("📌 3. ĐĂNG KÝ SYSTEMS VỚI HUB")
print("-" * 50)

# Đăng ký các systems đã có
registered = 0
for code in systems_43:
    folder = f"SDA/{code}"
    if os.path.exists(folder):
        try:
            hub.register_system(code, {'name': code, 'status': 'active'})
            registered += 1
        except:
            pass

print(f"   ✅ Đã đăng ký {registered} systems với HUB")

# Lấy danh sách systems từ HUB
systems = hub.get_systems()
print(f"   📦 Systems trong HUB: {len(systems)}")
print(f"   Systems: {systems}")

print()
print("=" * 65)
print("✅ KIỂM TRA HOÀN TẤT!")
