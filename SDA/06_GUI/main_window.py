# ============================================================
# main_window.py - Cửa sổ chính với quyền theo role
# ============================================================

import os
import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

# Role hierarchy
ROLE_HIERARCHY = {
    "super_admin": 10,
    "system_admin": 9,
    "security_admin": 8,
    "dba": 7,
    "operations_manager": 6,
    "team_leader": 5,
    "analyst": 4,
    "operator": 3,
    "user": 2,
    "guest": 1
}

class MainWindow(QMainWindow):
    """Cửa sổ chính của hệ thống SDA"""
    
    def __init__(self, user_data=None):
        super().__init__()
        self.user_data = user_data or {}
        self.role = self.user_data.get("role", "user")
        self.role_level = ROLE_HIERARCHY.get(self.role, 1)
        
        role_names = {
            "super_admin": "👑 Super Admin",
            "system_admin": "⚙️ System Admin",
            "security_admin": "🔒 Security Admin",
            "dba": "🗄️ DBA",
            "operations_manager": "📊 Operations Manager",
            "team_leader": "👥 Team Leader",
            "analyst": "📈 Analyst",
            "operator": "🖥️ Operator",
            "user": "👤 User",
            "guest": "👋 Guest"
        }
        self.role_display = role_names.get(self.role, "User")
        
        self.setWindowTitle(f"SDA System - {self.role_display}")
        self.setGeometry(100, 100, 1300, 750)
        
        self.init_ui()
        self.init_menu()
        self.init_statusbar()
        self.setup_permissions()
    
    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Header
        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0a192f, stop:1 #172a45);
                border-bottom: 2px solid #64ffda;
            }
        """)
        header_layout = QHBoxLayout(header)
        
        # Title
        title = QLabel("📊 SDA System")
        title.setStyleSheet("color: #64ffda; font-size: 24px; font-weight: bold;")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # User info
        name = self.user_data.get("fullname", "User")
        user_label = QLabel(f"{self.role_display} | {name}")
        user_label.setStyleSheet("color: #ccd6f6; font-size: 14px;")
        header_layout.addWidget(user_label)
        
        # Logout
        logout_btn = QPushButton("🚪 Đăng xuất")
        logout_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255,255,255,0.05);
                color: #8892b0;
                border: 1px solid #233554;
                border-radius: 6px;
                padding: 6px 16px;
            }
            QPushButton:hover {
                background: rgba(255,255,255,0.1);
                color: #ccd6f6;
            }
        """)
        logout_btn.clicked.connect(self.logout)
        header_layout.addWidget(logout_btn)
        
        layout.addWidget(header)
        
        # Content
        content = QFrame()
        content.setStyleSheet("background: #0a192f;")
        content_layout = QHBoxLayout(content)
        content_layout.setContentsMargins(10, 10, 10, 10)
        
        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(220)
        self.sidebar.setStyleSheet("""
            QFrame {
                background: #112240;
                border-radius: 10px;
            }
        """)
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setSpacing(5)
        
        # User avatar
        avatar = QLabel("👤")
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setStyleSheet("font-size: 50px; padding: 10px;")
        sidebar_layout.addWidget(avatar)
        
        name_label = QLabel(name)
        name_label.setAlignment(Qt.AlignCenter)
        name_label.setStyleSheet("color: #ccd6f6; font-size: 16px; font-weight: bold;")
        sidebar_layout.addWidget(name_label)
        
        role_label = QLabel(self.role_display)
        role_label.setAlignment(Qt.AlignCenter)
        role_label.setStyleSheet("color: #64ffda; font-size: 13px;")
        sidebar_layout.addWidget(role_label)
        
        sidebar_layout.addSpacing(20)
        
        # Menu items
        menus = [
            ("🏠", "Dashboard", "dashboard", 1),
            ("📊", "Báo cáo", "reports", 1),
            ("👥", "Người dùng", "users", 2),
            ("⚙️", "Cài đặt", "settings", 3),
            ("🔒", "Bảo mật", "security", 4),
            ("🗄️", "Database", "database", 5),
            ("📈", "Phân tích", "analytics", 6),
            ("❓", "Trợ giúp", "help", 1),
        ]
        
        self.menu_buttons = []
        for icon, text, name, min_level in menus:
            btn = QPushButton(f"{icon} {text}")
            btn.setProperty("menu_name", name)
            btn.setProperty("min_level", min_level)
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
                QPushButton[disabled="true"] {
                    color: #3a4a6a;
                }
            """)
            btn.clicked.connect(lambda checked, n=name: self.menu_clicked(n))
            
            # Check permissions
            if self.role_level < min_level:
                btn.setEnabled(False)
                btn.setToolTip("Bạn không có quyền truy cập tính năng này")
            
            sidebar_layout.addWidget(btn)
            self.menu_buttons.append(btn)
        
        sidebar_layout.addStretch()
        
        # Version
        version = QLabel("v3.0.0")
        version.setAlignment(Qt.AlignCenter)
        version.setStyleSheet("color: #495670; font-size: 11px; padding: 10px;")
        sidebar_layout.addWidget(version)
        
        content_layout.addWidget(self.sidebar)
        
        # Main content
        self.content_area = QStackedWidget()
        self.content_area.setStyleSheet("""
            QStackedWidget {
                background: #0a192f;
                border-radius: 10px;
            }
        """)
        
        # Pages
        self.pages = {}
        page_classes = {
            "dashboard": self.create_dashboard,
            "reports": self.create_reports,
            "users": self.create_users,
            "settings": self.create_settings,
            "security": self.create_security,
            "database": self.create_database,
            "analytics": self.create_analytics,
            "help": self.create_help,
        }
        
        for name, create_func in page_classes.items():
            widget = create_func()
            self.content_area.addWidget(widget)
            self.pages[name] = widget
        
        content_layout.addWidget(self.content_area)
        layout.addWidget(content)
    
    def setup_permissions(self):
        """Thiết lập permissions dựa trên role"""
        permissions = {
            "super_admin": ["dashboard", "reports", "users", "settings", "security", "database", "analytics", "help"],
            "system_admin": ["dashboard", "reports", "users", "settings", "database", "help"],
            "security_admin": ["dashboard", "reports", "users", "security", "help"],
            "dba": ["dashboard", "reports", "database", "help"],
            "operations_manager": ["dashboard", "reports", "analytics", "help"],
            "team_leader": ["dashboard", "reports", "help"],
            "analyst": ["dashboard", "reports", "analytics", "help"],
            "operator": ["dashboard", "help"],
            "user": ["dashboard", "help"],
            "guest": ["dashboard", "help"]
        }
        
        allowed = permissions.get(self.role, ["dashboard", "help"])
        
        for btn in self.menu_buttons:
            menu_name = btn.property("menu_name")
            if menu_name not in allowed:
                btn.setEnabled(False)
                btn.setStyleSheet("""
                    QPushButton {
                        background: transparent;
                        color: #3a4a6a;
                        border: none;
                        padding: 12px 15px;
                        text-align: left;
                        font-size: 14px;
                        border-radius: 8px;
                    }
                """)
                btn.setToolTip("Bạn không có quyền truy cập tính năng này")
    
    def create_dashboard(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("📊 Dashboard")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        # Stats
        stats_layout = QHBoxLayout()
        stats = [
            ("📁", "Tổng file", "650", "#64ffda"),
            ("📊", "Modules", "34", "#f6a8a8"),
            ("👥", "Người dùng", "10", "#a8d8f6"),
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
        
        # Welcome
        name = self.user_data.get("fullname", "User")
        role_display = self.role_display
        welcome = QLabel(f"👋 Chào mừng {name} ({role_display})!")
        welcome.setStyleSheet("color: #64ffda; font-size: 18px; padding: 20px;")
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
        
        info = QLabel("📋 Báo cáo hệ thống")
        info.setStyleSheet("color: #8892b0; font-size: 16px;")
        layout.addWidget(info)
        
        # Report list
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
                QPushButton:hover {
                    background: #1a2f5a;
                }
            """)
            btn.clicked.connect(lambda: self.show_report(report_id))
            layout.addWidget(btn)
        
        layout.addStretch()
        return widget
    
    def create_users(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("👥 Quản lý người dùng")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        # User list
        try:
            import json
            with open("users.json", "r", encoding="utf-8") as f:
                users = json.load(f)
            
            table = QTableWidget()
            table.setColumnCount(4)
            table.setHorizontalHeaderLabels(["User", "Full Name", "Role", "Active"])
            table.setRowCount(len(users))
            
            row = 0
            for username, info in users.items():
                table.setItem(row, 0, QTableWidgetItem(username))
                table.setItem(row, 1, QTableWidgetItem(info.get("fullname", "")))
                table.setItem(row, 2, QTableWidgetItem(info.get("role", "")))
                table.setItem(row, 3, QTableWidgetItem("✅" if info.get("active", True) else "❌"))
                row += 1
            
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
            layout.addWidget(table)
        except:
            info = QLabel("Không thể tải danh sách người dùng")
            info.setStyleSheet("color: #8892b0; font-size: 16px;")
            layout.addWidget(info)
        
        layout.addStretch()
        return widget
    
    def create_settings(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("⚙️ Cài đặt hệ thống")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        info = QLabel("Cài đặt đang được phát triển...")
        info.setStyleSheet("color: #8892b0; font-size: 16px;")
        layout.addWidget(info)
        layout.addStretch()
        return widget
    
    def create_security(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("🔒 Bảo mật hệ thống")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        info = QLabel("Quản lý bảo mật đang được phát triển...")
        info.setStyleSheet("color: #8892b0; font-size: 16px;")
        layout.addWidget(info)
        layout.addStretch()
        return widget
    
    def create_database(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("🗄️ Database Management")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        info = QLabel("Quản lý database đang được phát triển...")
        info.setStyleSheet("color: #8892b0; font-size: 16px;")
        layout.addWidget(info)
        layout.addStretch()
        return widget
    
    def create_analytics(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("📈 Phân tích dữ liệu")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        info = QLabel("Phân tích đang được phát triển...")
        info.setStyleSheet("color: #8892b0; font-size: 16px;")
        layout.addWidget(info)
        layout.addStretch()
        return widget
    
    def create_help(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("❓ Trợ giúp")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        
        help_text = QLabel("""
        <b>SDA System v3.0</b><br>
        Smart Data Analysis<br><br>
        👤 <b>Người dùng hiện tại:</b> {}<br>
        🔑 <b>Role:</b> {}<br>
        📧 <b>Email:</b> {}<br><br>
        📞 <b>Hỗ trợ:</b> support@sda.com<br>
        🌐 <b>Website:</b> https://sda.com
        """.format(
            self.user_data.get("fullname", "Unknown"),
            self.role_display,
            self.user_data.get("email", "N/A")
        ))
        help_text.setStyleSheet("color: #8892b0; font-size: 14px; padding: 20px;")
        layout.addWidget(help_text)
        layout.addStretch()
        return widget
    
    def show_report(self, report_id):
        QMessageBox.information(self, "Báo cáo", f"Đang tạo báo cáo: {report_id}")
    
    def init_menu(self):
        menubar = self.menuBar()
        menubar.setStyleSheet("""
            QMenuBar {
                background: #0a192f;
                color: #8892b0;
                border-bottom: 1px solid #233554;
            }
            QMenuBar::item {
                padding: 6px 12px;
            }
            QMenuBar::item:selected {
                background: #112240;
                color: #ccd6f6;
            }
        """)
        
        file_menu = menubar.addMenu("File")
        file_menu.addAction("Đăng xuất", self.logout)
        file_menu.addSeparator()
        file_menu.addAction("Thoát", self.close)
        
        view_menu = menubar.addMenu("View")
        for name in ["dashboard", "reports", "users"]:
            if hasattr(self, f"menu_{name}"):
                view_menu.addAction(name.capitalize(), lambda n=name: self.menu_clicked(n))
        
        help_menu = menubar.addMenu("Help")
        help_menu.addAction("About", self.show_about)
    
    def init_statusbar(self):
        status = self.statusBar()
        status.setStyleSheet("""
            QStatusBar {
                background: #112240;
                color: #8892b0;
                border-top: 1px solid #233554;
            }
        """)
        status.showMessage("✅ Sẵn sàng | Role: " + self.role_display)
    
    def menu_clicked(self, name):
        if name in self.pages:
            self.content_area.setCurrentWidget(self.pages[name])
    
    def logout(self):
        reply = QMessageBox.question(self, "Xác nhận", 
            "Bạn có chắc muốn đăng xuất?",
            QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.close()
            os.execl(sys.executable, sys.executable, *sys.argv)
    
    def show_about(self):
        QMessageBox.about(self, "About SDA",
            "SDA System v3.0\n"
            "Smart Data Analysis\n"
            f"User: {self.user_data.get('fullname', 'Unknown')}\n"
            f"Role: {self.role_display}\n"
            "© 2026 All Rights Reserved")
