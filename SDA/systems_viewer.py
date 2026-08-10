# ============================================================
# systems_viewer.py - Hiển thị danh sách 43 hệ thống SDA
# ============================================================

import os
import sys
import json
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class SystemsViewer(QMainWindow):
    """Hiển thị danh sách 43 hệ thống SDA"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SDA - Danh sách hệ thống (43 Systems)")
        self.setGeometry(100, 100, 1200, 700)
        
        self.init_ui()
        self.load_systems()
    
    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Header
        header = QLabel("📋 DANH SÁCH 43 HỆ THỐNG SDA")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-size: 24px; font-weight: bold; color: #64ffda; padding: 15px;")
        layout.addWidget(header)
        
        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                background: #0a192f;
                border: 1px solid #233554;
            }
            QTabBar::tab {
                background: #112240;
                color: #8892b0;
                padding: 10px 20px;
                border: 1px solid #233554;
            }
            QTabBar::tab:selected {
                background: #1a2f5a;
                color: #64ffda;
            }
        """)
        layout.addWidget(self.tabs)
        
        # Status bar
        self.status_label = QLabel("Sẵn sàng")
        self.status_label.setStyleSheet("color: #8892b0; padding: 5px;")
        layout.addWidget(self.status_label)
    
    def load_systems(self):
        """Tải danh sách hệ thống từ file systems.json"""
        try:
            with open("systems.json", "r", encoding="utf-8-sig") as f:
                data = json.load(f)
            
            systems = data.get("systems", [])
            categories = data.get("categories", {})
            
            # Nhóm theo category
            grouped = {}
            for system in systems:
                cat = system.get("category", "Unknown")
                if cat not in grouped:
                    grouped[cat] = []
                grouped[cat].append(system)
            
            # Tạo tab cho mỗi category
            for cat, cat_name in categories.items():
                if cat in grouped:
                    tab = self.create_category_tab(grouped[cat], cat, cat_name)
                    self.tabs.addTab(tab, cat)
            
            # Tab tổng hợp
            all_tab = self.create_all_tab(systems)
            self.tabs.addTab(all_tab, "📊 Tất cả")
            
            self.status_label.setText(f"✅ Đã tải {len(systems)} hệ thống")
            
        except Exception as e:
            self.status_label.setText(f"❌ Lỗi: {e}")
    
    def create_category_tab(self, systems, cat, cat_name):
        """Tạo tab cho một category"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Header
        header = QLabel(f"{cat_name} ({len(systems)} hệ thống)")
        header.setStyleSheet("color: #ccd6f6; font-size: 18px; font-weight: bold; padding: 10px;")
        layout.addWidget(header)
        
        # Table
        table = QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["STT", "Mã", "Tên hệ thống", "Đường dẫn"])
        table.setStyleSheet("""
            QTableWidget {
                background: #112240;
                color: #ccd6f6;
                gridline-color: #233554;
            }
            QHeaderView::section {
                background: #0a192f;
                color: #8892b0;
                padding: 8px;
                border: 1px solid #233554;
            }
        """)
        
        table.setRowCount(len(systems))
        for i, system in enumerate(systems):
            table.setItem(i, 0, QTableWidgetItem(str(i + 1)))
            table.setItem(i, 1, QTableWidgetItem(system.get("code", "")))
            table.setItem(i, 2, QTableWidgetItem(system.get("name", "")))
            table.setItem(i, 3, QTableWidgetItem(system.get("path", "")))
        
        table.resizeColumnsToContents()
        layout.addWidget(table)
        
        return widget
    
    def create_all_tab(self, all_systems):
        """Tạo tab tổng hợp tất cả hệ thống"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Header
        header = QLabel(f"📊 TỔNG HỢP 43 HỆ THỐNG SDA")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("color: #64ffda; font-size: 20px; font-weight: bold; padding: 15px;")
        layout.addWidget(header)
        
        # Table
        table = QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["STT", "Mã", "Tên hệ thống", "Danh mục"])
        table.setStyleSheet("""
            QTableWidget {
                background: #112240;
                color: #ccd6f6;
                gridline-color: #233554;
            }
            QHeaderView::section {
                background: #0a192f;
                color: #8892b0;
                padding: 8px;
                border: 1px solid #233554;
            }
        """)
        
        table.setRowCount(len(all_systems))
        for i, system in enumerate(all_systems):
            table.setItem(i, 0, QTableWidgetItem(str(i + 1)))
            table.setItem(i, 1, QTableWidgetItem(system.get("code", "")))
            table.setItem(i, 2, QTableWidgetItem(system.get("name", "")))
            
            cat = system.get("category", "")
            cat_name = {
                "Core": "🏗️ Hệ thống lõi",
                "Interface": "🖥️ Giao diện",
                "Security": "🛡️ Bảo mật",
                "Data": "📊 Dữ liệu",
                "Document": "📂 Tài liệu",
                "Workflow": "🔄 Quy trình",
                "Monitoring": "📡 Giám sát",
                "Integration": "🔌 Tích hợp",
                "Admin": "🛠️ Quản trị",
                "Support": "🧪 Phụ trợ"
            }.get(cat, cat)
            table.setItem(i, 3, QTableWidgetItem(cat_name))
        
        table.resizeColumnsToContents()
        layout.addWidget(table)
        
        return widget

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    viewer = SystemsViewer()
    viewer.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
