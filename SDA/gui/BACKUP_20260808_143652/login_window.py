# ============================================================
# login_window.py - TRANG ĐĂNG NHẬP SDA
# ============================================================

import os
import sys
import json
import hashlib
from pathlib import Path
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class LoginWindow(QMainWindow):
    login_successful = pyqtSignal(dict)
    
    ROLES = {
        "super_admin": {"icon": "👑", "color": "#ff6b6b", "name": "Super Admin", "level": 10},
        "system_admin": {"icon": "⚙️", "color": "#64ffda", "name": "System Admin", "level": 9},
        "security_admin": {"icon": "🔒", "color": "#ffd93d", "name": "Security Admin", "level": 8},
        "dba": {"icon": "🗄️", "color": "#a29bfe", "name": "DBA", "level": 7},
        "operations_manager": {"icon": "📊", "color": "#fd79a8", "name": "Ops Manager", "level": 6},
        "team_leader": {"icon": "👥", "color": "#00cec9", "name": "Team Leader", "level": 5},
        "analyst": {"icon": "📈", "color": "#fdcb6e", "name": "Analyst", "level": 4},
        "operator": {"icon": "🖥️", "color": "#00b894", "name": "Operator", "level": 3},
        "user": {"icon": "👤", "color": "#74b9ff", "name": "User", "level": 2},
        "guest": {"icon": "👋", "color": "#dfe6e9", "name": "Guest", "level": 1}
    }
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SDA - Đăng nhập hệ thống")
        self.setMinimumSize(750, 780)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self.users_file = Path("users.json")
        self.init_ui()
        self.center_window()
        self.load_demo_accounts()
    
    def center_window(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
    
    def load_demo_accounts(self):
        try:
            if self.users_file.exists():
                with open(self.users_file, 'r', encoding='utf-8-sig') as f:
                    users = json.load(f)
                    print(f"[INFO] Đã tải {len(users)} tài khoản")
        except Exception as e:
            print(f"[ERROR] Lỗi load demo: {e}")
    
    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(0)
        
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0a192f, stop:1 #172a45);
                border-radius: 20px;
                border: 1px solid #233554;
            }
        """)
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(30, 20, 30, 20)
        container_layout.setSpacing(10)
        main_layout.addWidget(container)
        
        # HEADER
        header_layout = QHBoxLayout()
        header_layout.addStretch()
        
        min_btn = QPushButton("─")
        min_btn.setFixedSize(35, 35)
        min_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255,255,255,0.05);
                border: none;
                font-size: 18px;
                color: #8892b0;
                border-radius: 17px;
            }
            QPushButton:hover { background: rgba(255,255,255,0.15); color: #ccd6f6; }
        """)
        min_btn.clicked.connect(self.showMinimized)
        header_layout.addWidget(min_btn)
        
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(35, 35)
        close_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255,255,255,0.05);
                border: none;
                font-size: 18px;
                color: #8892b0;
                border-radius: 17px;
            }
            QPushButton:hover { background: #ff4444; color: white; }
        """)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)
        
        container_layout.addLayout(header_layout)
        
        logo = QLabel("🔐")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("font-size: 50px; padding: 5px;")
        container_layout.addWidget(logo)
        
        title = QLabel("SDA System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: #64ffda;
                letter-spacing: 3px;
            }
        """)
        container_layout.addWidget(title)
        
        subtitle = QLabel("Smart Data Analysis v3.0 | 10 Roles")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #8892b0; font-size: 12px; letter-spacing: 3px;")
        container_layout.addWidget(subtitle)
        
        container_layout.addSpacing(10)
        
        # BẢNG DEMO
        demo_label = QLabel("⚡ ĐĂNG NHẬP NHANH")
        demo_label.setAlignment(Qt.AlignCenter)
        demo_label.setStyleSheet("""
            QLabel {
                color: #64ffda;
                font-size: 14px;
                font-weight: bold;
                letter-spacing: 3px;
                padding: 8px;
                background: rgba(100,255,218,0.05);
                border-radius: 8px;
            }
        """)
        container_layout.addWidget(demo_label)
        
        demo_table = QTableWidget()
        demo_table.setColumnCount(5)
        demo_table.setHorizontalHeaderLabels(["", "Username", "Role", "Level", "Action"])
        demo_table.setRowCount(10)
        demo_table.setFixedHeight(380)
        demo_table.setStyleSheet("""
            QTableWidget {
                background: rgba(255,255,255,0.03);
                color: #ccd6f6;
                border: 1px solid #233554;
                border-radius: 10px;
                gridline-color: #233554;
                font-size: 13px;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QHeaderView::section {
                background: #0a192f;
                color: #64ffda;
                padding: 10px;
                border: 1px solid #233554;
                font-weight: bold;
                font-size: 13px;
            }
        """)
        
        demo_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        demo_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        demo_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        demo_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        demo_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        
        demo_list = [
            ("👑", "demo_superadmin", "Super Admin", "10"),
            ("⚙️", "demo_sysadmin", "System Admin", "9"),
            ("🔒", "demo_secadmin", "Security Admin", "8"),
            ("🗄️", "demo_dba", "DBA", "7"),
            ("📊", "demo_opsmanager", "Ops Manager", "6"),
            ("👥", "demo_teamleader", "Team Leader", "5"),
            ("📈", "demo_analyst", "Analyst", "4"),
            ("🖥️", "demo_operator", "Operator", "3"),
            ("👤", "demo_user", "User", "2"),
            ("👋", "demo_guest", "Guest", "1"),
        ]
        
        for row, (icon, username, role_name, level) in enumerate(demo_list):
            icon_item = QTableWidgetItem(icon)
            icon_item.setTextAlignment(Qt.AlignCenter)
            demo_table.setItem(row, 0, icon_item)
            
            user_item = QTableWidgetItem(username)
            user_item.setTextAlignment(Qt.AlignCenter)
            demo_table.setItem(row, 1, user_item)
            
            role_item = QTableWidgetItem(role_name)
            role_item.setTextAlignment(Qt.AlignCenter)
            demo_table.setItem(row, 2, role_item)
            
            level_item = QTableWidgetItem(level)
            level_item.setTextAlignment(Qt.AlignCenter)
            demo_table.setItem(row, 3, level_item)
            
            login_btn = QPushButton("🔑 Đăng nhập")
            login_btn.setProperty("username", username)
            login_btn.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #64ffda, stop:1 #00bfa5);
                    color: #0a192f;
                    border: none;
                    border-radius: 6px;
                    padding: 6px 14px;
                    font-size: 12px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #7fffe0, stop:1 #1ad5b7);
                }
                QPushButton:pressed {
                    padding: 5px 13px;
                }
            """)
            login_btn.clicked.connect(lambda checked, u=username: self.demo_login(u))
            demo_table.setCellWidget(row, 4, login_btn)
        
        demo_table.setEditTriggers(QTableWidget.NoEditTriggers)
        demo_table.setSelectionMode(QTableWidget.NoSelection)
        container_layout.addWidget(demo_table)
        
        # HOẶC ĐĂNG NHẬP THỦ CÔNG
        or_label = QLabel("─ hoặc ─")
        or_label.setAlignment(Qt.AlignCenter)
        or_label.setStyleSheet("color: #495670; font-size: 12px; padding: 5px;")
        container_layout.addWidget(or_label)
        
        manual_frame = QFrame()
        manual_frame.setStyleSheet("""
            QFrame {
                background: rgba(255,255,255,0.03);
                border-radius: 10px;
                border: 1px solid #233554;
                padding: 12px;
            }
        """)
        manual_layout = QGridLayout(manual_frame)
        manual_layout.setSpacing(10)
        
        user_label = QLabel("👤 Tên đăng nhập:")
        user_label.setStyleSheet("color: #ccd6f6; font-weight: bold; font-size: 13px;")
        manual_layout.addWidget(user_label, 0, 0)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Nhập tên đăng nhập...")
        self.username_input.setStyleSheet("""
            QLineEdit {
                background: rgba(255,255,255,0.05);
                border: 2px solid #233554;
                border-radius: 8px;
                padding: 10px 14px;
                color: #ccd6f6;
                font-size: 14px;
                min-height: 35px;
            }
            QLineEdit:focus { border-color: #64ffda; }
        """)
        manual_layout.addWidget(self.username_input, 0, 1)
        
        pass_label = QLabel("🔑 Mật khẩu:")
        pass_label.setStyleSheet("color: #ccd6f6; font-weight: bold; font-size: 13px;")
        manual_layout.addWidget(pass_label, 1, 0)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Nhập mật khẩu...")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background: rgba(255,255,255,0.05);
                border: 2px solid #233554;
                border-radius: 8px;
                padding: 10px 14px;
                color: #ccd6f6;
                font-size: 14px;
                min-height: 35px;
            }
            QLineEdit:focus { border-color: #64ffda; }
        """)
        manual_layout.addWidget(self.password_input, 1, 1)
        
        self.show_pass = QCheckBox("👁️ Hiển thị mật khẩu")
        self.show_pass.setStyleSheet("color: #8892b0; font-size: 12px;")
        self.show_pass.stateChanged.connect(self.toggle_password)
        manual_layout.addWidget(self.show_pass, 2, 1)
        
        self.login_btn = QPushButton("🚀 ĐĂNG NHẬP")
        self.login_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #64ffda, stop:1 #00bfa5);
                color: #0a192f;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-size: 16px;
                font-weight: bold;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #7fffe0, stop:1 #1ad5b7);
            }
            QPushButton:pressed { padding: 10px; }
        """)
        self.login_btn.clicked.connect(self.attempt_login)
        manual_layout.addWidget(self.login_btn, 3, 0, 1, 2)
        
        container_layout.addWidget(manual_frame)
        
        self.message_label = QLabel("")
        self.message_label.setAlignment(Qt.AlignCenter)
        self.message_label.setStyleSheet("color: #ff6b6b; font-size: 13px; min-height: 25px; padding: 5px;")
        container_layout.addWidget(self.message_label)
        
        footer = QLabel("© 2026 SDA System | Version 3.0 | 10 Roles")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: #495670; font-size: 11px; padding: 5px;")
        container_layout.addWidget(footer)
        
        self.username_input.returnPressed.connect(self.attempt_login)
        self.password_input.returnPressed.connect(self.attempt_login)
        self.username_input.setFocus()
    
    def toggle_password(self, state):
        if state == Qt.Checked:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
    
    def demo_login(self, username):
        self.username_input.setText(username)
        self.password_input.setText("demo123")
        self.show_message("⚡ Đang đăng nhập...", "#64ffda")
        QTimer.singleShot(300, self.attempt_login)
    
    def attempt_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            self.show_message("⚠️ Vui lòng nhập đầy đủ thông tin!", "#ff6b6b")
            return
        
        user_data = self.verify_user(username, password)
        if user_data:
            if not user_data.get("active", True):
                self.show_message("❌ Tài khoản đã bị khóa!", "#ff6b6b")
                return
            
            role = user_data.get("role", "user")
            role_info = self.ROLES.get(role, {"icon": "👤", "name": "User"})
            self.show_message(f"✅ Đăng nhập thành công! {role_info['icon']} {role_info['name']}", "#64ffda")
            self.login_successful.emit(user_data)
            QTimer.singleShot(500, self.close)
        else:
            self.show_message("❌ Sai tên đăng nhập hoặc mật khẩu!", "#ff6b6b")
            self.password_input.clear()
            self.password_input.setFocus()
    
    def verify_user(self, username, password):
        if not self.users_file.exists():
            return None
        
        try:
            with open(self.users_file, 'r', encoding='utf-8-sig') as f:
                users = json.load(f)
            
            if username in users:
                stored_hash = users[username]["password"]
                hashed = hashlib.sha256(password.encode()).hexdigest()
                if hashed == stored_hash:
                    return users[username]
        except Exception as e:
            print(f"[ERROR] Lỗi verify: {e}")
        return None
    
    def show_message(self, text, color):
        self.message_label.setText(text)
        self.message_label.setStyleSheet(f"color: {color}; font-size: 13px; min-height: 25px; padding: 5px;")
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()