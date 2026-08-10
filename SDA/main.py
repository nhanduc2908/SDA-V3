# ============================================================
# main.py - KHỞI ĐỘNG HỆ THỐNG SDA
# ============================================================

import os
import sys
import logging
from pathlib import Path
from datetime import datetime

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Khởi tạo Path Manager trước (đảm bảo chạy từ bất kỳ thư mục nào)
from path_manager import initialize_paths, get_path_manager
_pm = initialize_paths(mount_cwd=True)

LOG_DIR = _pm.get_path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

log_file = LOG_DIR / f"sda_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file, encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def check_pyqt5():
    try:
        import PyQt5
        from PyQt5.QtWidgets import QApplication
        logger.info("PyQt5 OK")
        return True
    except ImportError as e:
        logger.error(f"PyQt5 chua duoc cai dat: {e}")
        print("\n" + "=" * 60)
        print("PyQt5 CHUA DUOC CAI DAT!")
        print("=" * 60)
        print("\nCach cai dat:")
        print("  1. pip install PyQt5")
        print("  2. pip install PyQt5-tools")
        print("=" * 60)
        return False

def check_config_files():
    from config_generator import ConfigGenerator

    required_files = [
        "users.json",
        "config.json",
        "gui/__init__.py",
        "gui/login_window.py",
        "gui/main_window.py"
    ]

    root = _pm.root

    # Tu dong tao file cau hinh con thieu (users.json, config.json, logs/)
    generator = ConfigGenerator(root)
    report = generator.ensure_all()
    if report.get("users.json"):
        logger.info("Tu dong tao users.json")
    if report.get("config.json"):
        logger.info("Tu dong tao config.json")

    missing = []
    for file in required_files:
        if not (root / file).exists():
            missing.append(file)

    if missing:
        logger.warning(f"Thieu cac file: {missing}")
        print("\nCANH BAO: Thieu file cau hinh!")
        for f in missing:
            print(f"   - {f}")
        return False
    logger.info("Tat ca file cau hinh da san sang")
    return True

def main():
    print("""
    ================================================
             SMART DATA ANALYSIS v3.0
                 10 Roles System
    ================================================
    """)

    logger.info("=" * 60)
    logger.info("KHOI DONG HE THONG SDA")
    logger.info("=" * 60)
    logger.info(f"Thu muc: {os.getcwd()}")
    logger.info(f"Python: {sys.version}")
    logger.info(f"Log: {log_file}")

    logger.info("Kiem tra file cau hinh...")
    if not check_config_files():
        print("\nHe thong co the khong hoat dong dung!")
        choice = input("Ban co muon tiep tuc? (Y/N): ").strip().upper()
        if choice != 'Y':
            print("Thoat chuong trinh.")
            return

    logger.info("Kiem tra PyQt5...")
    if not check_pyqt5():
        input("\nNhan Enter de thoat...")
        return

    try:
        from PyQt5.QtWidgets import QApplication
        from gui.login_window import LoginWindow
        from gui.main_window import MainWindow

        app = QApplication(sys.argv)
        app.setStyle('Fusion')

        login = LoginWindow()

        def on_login_success(user_data):
            logger.info(f"Dang nhap: {user_data.get('fullname')} ({user_data.get('role')})")
            main_win = MainWindow(user_data)
            main_win.show()

        login.login_successful.connect(on_login_success)
        login.show()

        logger.info("He thong da khoi dong thanh cong!")
        sys.exit(app.exec_())

    except ImportError as e:
        logger.error(f"Loi import: {e}")
        print(f"\nLoi: {e}")
        print("\nCach khac phuc:")
        print("  1. pip install PyQt5")
        print("  2. pip install PyQt5-tools")
        input("\nNhan Enter de thoat...")

    except Exception as e:
        logger.error(f"Loi: {e}")
        print(f"\nLoi: {e}")
        import traceback
        traceback.print_exc()
        input("\nNhan Enter de thoat...")

if __name__ == "__main__":
    main()

