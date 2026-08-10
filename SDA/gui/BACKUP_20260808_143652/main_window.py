# ============================================================
# main_window.py - CỬA SỔ CHÍNH SDA
# ============================================================

import os
import sys
import json
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from .systems_dashboard import SystemsDashboard

ROLE_DEFS = {
    "super_admin": {"level": 10, "icon": "👑", "color": "#ff6b6b", "name": "Super Admin"},
    "system_admin": {"level": 9, "icon": "⚙️", "color": "#64ffda", "name": "System Admin"},
    "security_admin": {"level": 8, "icon": "🔒", "color": "#ffd93d", "name": "Security Admin"},
    "dba": {"level": 7, "icon": "🗄️", "color": "#a29bfe", "name": "DBA"},
    "operations_manager": {"level": 6, "icon": "📊", "color": "#fd79a8", "name": "Ops Manager"},
    "team_leader": {"level": 5, "icon": "👥", "color": "#00cec9", "name": "Team Leader"},
    "analyst": {"level": 4, "icon": "📈", "color": "#fdcb6e", "name": "Analyst"},
    "operator": {"level": 3, "icon": "🖥️", "color": "#00b894", "name": "Operator"},
    "user": {"level": 2, "icon": "👤", "color": "#74b9ff", "name": "User"},
    "guest": {"level": 1, "icon": "👋", "color": "#dfe6e9", "name": "Guest"}
}

class MainWindow(QMainWindow):
    def __init__(self, user_data=None):
        super().__init__()
        self.user_data = user_data or {}
        self.role = self.user_data.get("role", "guest")
        
        role_info = ROLE_DEFS.get(self.role, {"icon": "👤", "color": "#74b9ff", "name": "User", "level": 1})
        self.role_level = role_info["level"]
        self.role_display = f"{role_info['icon']} {role_info['name']}"
        self.role_color = role_info["color"]
        self.role_icon = role_info["icon"]
        
        self.setWindowTitle(f"SDA System - {role_info['name']}")
        self.setGeometry(100, 100, 1100, 700)
        self.setStyleSheet("QMainWindow { background: #0a192f; }")
        
        self.init_ui()
        self.center_window()
        self.setup_permissions()
    
    def center_window(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
    
    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0a192f, stop:1 #172a45);
                border-bottom: 2px solid {self.role_color};
            }}
        """)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 10, 20, 10)
        
        title = QLabel("📊 SDA System")
        title.setStyleSheet(f"""
            QLabel {{
                color: {self.role_color};
                font-size: 22px;
                font-weight: bold;
                letter-spacing: 2px;
            }}
        """)
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        name = self.user_data.get("fullname", "User")
        user_label = QLabel(f"{self.role_display} | {name}")
        user_label.setStyleSheet("color: #ccd6f6; font-size: 14px;")
        header_layout.addWidget(user_label)
        
        logout_btn = QPushButton("🚪 Đăng xuất")
        logout_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255,255,255,0.05);
                color: #8892b0;
                border: 1px solid #233554;
                border-radius: 6px;
                padding: 6px 16px;
                font-size: 13px;
            }
            QPushButton:hover {
                background: rgba(255,255,255,0.1);
                color: #ccd6f6;
            }
        """)
        logout_btn.clicked.connect(self.logout)
        header_layout.addWidget(logout_btn)
        
        layout.addWidget(header)
        
        content = QFrame()
        content.setStyleSheet("background: #0a192f;")
        content_layout = QHBoxLayout(content)
        content_layout.setContentsMargins(10, 10, 10, 10)
        content_layout.setSpacing(10)
        
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("""
            QFrame {
                background: #112240;
                border-radius: 10px;
            }
        """)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setSpacing(5)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        
        avatar = QLabel(self.role_icon)
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setStyleSheet("font-size: 50px; padding: 5px;")
        sidebar_layout.addWidget(avatar)
        
        name_label = QLabel(name)
        name_label.setAlignment(Qt.AlignCenter)
        name_label.setStyleSheet("color: #ccd6f6; font-size: 16px; font-weight: bold;")
        sidebar_layout.addWidget(name_label)
        
        role_label = QLabel(self.role_display)
        role_label.setAlignment(Qt.AlignCenter)
        role_label.setStyleSheet(f"color: {self.role_color}; font-size: 13px;")
        sidebar_layout.addWidget(role_label)
        
        level_label = QLabel(f"Level: {self.role_level}/10")
        level_label.setAlignment(Qt.AlignCenter)
        level_label.setStyleSheet("color: #495670; font-size: 12px;")
        sidebar_layout.addWidget(level_label)
        
        sidebar_layout.addSpacing(20)
        
        menus = [
            ("🏠", "Dashboard", "dashboard"),
            ("📊", "Báo cáo", "reports"),
            ("👥", "Người dùng", "users"),
            ("🌐", "Hệ thống 43", "systems"),
            ("⚙️", "Cài đặt", "settings"),
            ("❓", "Trợ giúp", "help"),
        ]
        
        self.menu_buttons = []
        for icon, text, name in menus:
            btn = QPushButton(f"{icon} {text}")
            btn.setProperty("menu_name", name)
            btn.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    color: #8892b0;
                    border: none;
                    padding: 12px 15px;
                    text-align: left;
                    font-size: 14px;
                    border-radius: 8px;
                }
                QPushButton:hover {
                    background: rgba(100, 255, 218, 0.1);
                    color: #ccd6f6;
                }
                QPushButton:pressed {
                    background: rgba(100, 255, 218, 0.2);
                }
            """)
            btn.clicked.connect(lambda checked, n=name: self.menu_clicked(n))
            sidebar_layout.addWidget(btn)
            self.menu_buttons.append(btn)
        
        sidebar_layout.addStretch()
        version = QLabel("v3.0.0 | 10 Roles")
        version.setAlignment(Qt.AlignCenter)
        version.setStyleSheet("color: #495670; font-size: 11px; padding: 10px;")
        sidebar_layout.addWidget(version)
        
        content_layout.addWidget(sidebar)
        
        self.content_area = QStackedWidget()
        self.content_area.setStyleSheet("""
            QStackedWidget {
                background: #0a192f;
                border-radius: 10px;
            }
        """)
        
        pages = {
            "dashboard": self.create_dashboard,
            "reports": self.create_reports,
            "users": self.create_users,
            "systems": self.create_systems,
            "settings": self.create_settings,
            "help": self.create_help,
        }
        
        self.page_widgets = {}
        for name, create_func in pages.items():
            widget = create_func()
            self.content_area.addWidget(widget)
            self.page_widgets[name] = widget
        
        content_layout.addWidget(self.content_area)
        layout.addWidget(content)
        
        status = self.statusBar()
        status.setStyleSheet("""
            QStatusBar {
                background: #112240;
                color: #8892b0;
                border-top: 1px solid #233554;
            }
        """)
        status.showMessage(f"✅ Sẵn sàng | Role: {self.role_display} | Level: {self.role_level}/10")
    
    def setup_permissions(self):
        permissions = {
            "super_admin": ["dashboard", "reports", "users", "systems", "settings", "help"],
            "system_admin": ["dashboard", "reports", "users", "systems", "settings", "help"],
            "security_admin": ["dashboard", "reports", "users", "systems", "help"],
            "dba": ["dashboard", "reports", "systems", "settings", "help"],
            "operations_manager": ["dashboard", "reports", "systems", "help"],
            "team_leader": ["dashboard", "reports", "systems", "help"],
            "analyst": ["dashboard", "reports", "systems", "help"],
            "operator": ["dashboard", "systems", "help"],
            "user": ["dashboard", "systems", "help"],
            "guest": ["dashboard", "systems"]
        }
        
        allowed = permissions.get(self.role, ["dashboard"])
        for btn in self.menu_buttons:
            menu_name = btn.property("menu_name")
            if menu_name not in allowed:
                btn.setEnabled(False)
                btn.setToolTip("Bạn không có quyền truy cập tính năng này")
    
    def create_systems(self):
        """Trang Hệ thống 43 SDA"""
        return SystemsDashboard(self, user_data=self.user_data)
    
    def create_dashboard(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("📊 Dashboard")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        stats_layout = QHBoxLayout()
        stats = [
            ("📁", "Tổng file", "650", "#64ffda"),
            ("📊", "Modules", "34", "#f6a8a8"),
            ("👥", "Người dùng", "20", "#a8d8f6"),
            ("🔄", "Đang xử lý", "0", "#f6d8a8"),
        ]
        
        for icon, label, value, color in stats:
            card = QFrame()
            card.setStyleSheet(f"""
                QFrame {{
                    background: #112240;
                    border-radius: 12px;
                    padding: 15px;
                }}
            """)
            card_layout = QVBoxLayout(card)
            icon_label = QLabel(icon)
            icon_label.setStyleSheet("font-size: 32px;")
            card_layout.addWidget(icon_label)
            val_label = QLabel(value)
            val_label.setStyleSheet(f"color: {color}; font-size: 28px; font-weight: bold;")
            card_layout.addWidget(val_label)
            name_label = QLabel(label)
            name_label.setStyleSheet("color: #8892b0; font-size: 14px;")
            card_layout.addWidget(name_label)
            stats_layout.addWidget(card)
        
        layout.addLayout(stats_layout)
        name = self.user_data.get("fullname", "User")
        welcome = QLabel(f"👋 Chào mừng {name} ({self.role_display})!")
        welcome.setStyleSheet(f"color: {self.role_color}; font-size: 18px; padding: 20px;")
        layout.addWidget(welcome)
        layout.addStretch()
        return widget
    
    def create_reports(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        title = QLabel("📊 Báo cáo")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        reports = [
            ("📄", "Báo cáo người dùng", "users_report"),
            ("📈", "Báo cáo hoạt động", "activity_report"),
            ("🔒", "Báo cáo bảo mật", "security_report"),
        ]
        for icon, name, report_id in reports:
            btn = QPushButton(f"{icon} {name}")
            btn.setStyleSheet("""
                QPushButton {
                    background: #112240;
                    color: #ccd6f6;
                    border: 1px solid #233554;
                    border-radius: 8px;
                    padding: 12px;
                    text-align: left;
                    font-size: 14px;
                }
                QPushButton:hover { background: #1a2f5a; }
            """)
            btn.clicked.connect(lambda: QMessageBox.information(self, "Báo cáo", "Đang tạo báo cáo..."))
            layout.addWidget(btn)
        layout.addStretch()
        return widget
    
    def create_users(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        title = QLabel("👥 Quản lý người dùng (10 Roles)")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        try:
            with open("users.json", "r", encoding="utf-8-sig") as f:
                users = json.load(f)
            table = QTableWidget()
            table.setColumnCount(5)
            table.setHorizontalHeaderLabels(["Role", "Username", "Full Name", "Active", "Demo"])
            table.setRowCount(len(users))
            table.setStyleSheet("""
                QTableWidget {
                    background: #112240;
                    color: #ccd6f6;
                    border: none;
                    gridline-color: #233554;
                }
                QHeaderView::section {
                    background: #0a192f;
                    color: #8892b0;
                    padding: 8px;
                    border: none;
                }
            """)
            row = 0
            for username, info in users.items():
                role = info.get("role", "user")
                role_info = ROLE_DEFS.get(role, {"icon": "👤", "name": "User"})
                role_display = f"{role_info['icon']} {role_info['name']}"
                table.setItem(row, 0, QTableWidgetItem(role_display))
                table.setItem(row, 1, QTableWidgetItem(username))
                table.setItem(row, 2, QTableWidgetItem(info.get("fullname", "")))
                table.setItem(row, 3, QTableWidgetItem("✅" if info.get("active", True) else "❌"))
                table.setItem(row, 4, QTableWidgetItem("🎯" if info.get("is_demo", False) else "📌"))
                row += 1
            layout.addWidget(table)
        except:
            layout.addWidget(QLabel("Không thể tải danh sách người dùng"))
        layout.addStretch()
        return widget
    
    def create_settings(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        title = QLabel("⚙️ Cài đặt")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        layout.addWidget(QLabel("Cài đặt đang được phát triển..."))
        layout.addStretch()
        return widget
    
    def create_help(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        title = QLabel("❓ Trợ giúp")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        help_text = QLabel(f"""
        <b>SDA System v3.0</b><br>
        Smart Data Analysis<br><br>
        👤 <b>Người dùng:</b> {self.user_data.get('fullname', 'Unknown')}<br>
        🔑 <b>Role:</b> {self.role_display} (Level {self.role_level}/10)<br>
        📊 <b>10 Role trong hệ thống</b><br><br>
        📞 <b>Hỗ trợ:</b> support@sda.com<br>
        🌐 <b>Website:</b> https://sda.com
        """)
        help_text.setStyleSheet("color: #8892b0; font-size: 14px; padding: 20px;")
        layout.addWidget(help_text)
        layout.addStretch()
        return widget
    
    def menu_clicked(self, name):
        if name in self.page_widgets:
            self.content_area.setCurrentWidget(self.page_widgets[name])
    
    def logout(self):
        reply = QMessageBox.question(self, "Xác nhận", "Bạn có chắc muốn đăng xuất?",
            QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.close()
            os.execl(sys.executable, sys.executable, *sys.argv)