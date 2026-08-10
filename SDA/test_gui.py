# ============================================================
# test_gui.py - Kiểm tra GUI cơ bản
# ============================================================
import sys
from PyQt5.QtWidgets import QApplication, QLabel, QWidget

print("🔄 Đang khởi tạo ứng dụng test...")
app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("SDA Test - GUI OK")
window.setGeometry(100, 100, 400, 300)
window.setStyleSheet("background-color: #0A1628;")

label = QLabel("✅ GUI hoạt động bình thường!", window)
label.setStyleSheet("color: #4ECDC4; font-size: 24px; font-weight: bold;")
label.move(50, 120)

window.show()
print("✅ Cửa sổ test đã hiển thị!")
sys.exit(app.exec_())