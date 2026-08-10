# ============================================================
# login_window.py - Trang đăng nhập hệ thống SDA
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
    """Cửa sổ đăng nhập"""
    
    login_successful = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SDA - Đăng nhập hệ thống")
        self.setFixedSize(450, 650)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self.users_file = Path("users.json")
        self.init_ui()
        self.center_window()
    
    def center_window(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - 450) // 2
        y = (screen.height() - 650) // 2
        self.move(x, y)
    
    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Container
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0a192f, stop:1 #172a45);
                border-radius: 20px;
            }
        """)
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(40, 30, 40, 30)
        container_layout.setSpacing(12)
        main_layout.addWidget(container)
        
        # Close button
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
            QPushButton:hover {
                background: #ff4444;
                color: white;
            }
        """)
        close_btn.clicked.connect(self.close)
        
        header = QHBoxLayout()
        header.addStretch()
        header.addWidget(close_btn)
        container_layout.addLayout(header)
        
        # Logo
        logo = QLabel("🔐")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("font-size: 60px;")
        container_layout.addWidget(logo)
        
        # Title
        title = QLabel("SDA System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            QLabel {
                font-size: 32px;
                font-weight: bold;
                color: #64ffda;
                letter-spacing: 2px;
            }
        """)
        container_layout.addWidget(title)
        
        # Subtitle
        subtitle = QLabel("Smart Data Analysis v3.0")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("""
            QLabel {
                font-size: 13px;
                color: #8892b0;
                letter-spacing: 4px;
            }
        """)
        container_layout.addWidget(subtitle)
        
        container_layout.addSpacing(20)
        
        # Username
        user_label = QLabel("👤 Tên đăng nhập")
        user_label.setStyleSheet("color: #ccd6f6; font-weight: bold; font-size: 13px;")
        container_layout.addWidget(user_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Nhập tên đăng nhập...")
        self.username_input.setStyleSheet("""
            QLineEdit {
                background: rgba(255,255,255,0.05);
                border: 2px solid #233554;
                border-radius: 10px;
                padding: 12px 15px;
                color: #ccd6f6;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #64ffda;
            }
        """)
        container_layout.addWidget(self.username_input)
        
        # Password
        pass_label = QLabel("🔑 Mật khẩu")
        pass_label.setStyleSheet("color: #ccd6f6; font-weight: bold; font-size: 13px;")
        container_layout.addWidget(pass_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Nhập mật khẩu...")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background: rgba(255,255,255,0.05);
                border: 2px solid #233554;
                border-radius: 10px;
                padding: 12px 15px;
                color: #ccd6f6;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #64ffda;
            }
        """)
        container_layout.addWidget(self.password_input)
        
        # Show password
        self.show_pass = QCheckBox("👁️ Hiển thị mật khẩu")
        self.show_pass.setStyleSheet("""
            QCheckBox {
                color: #8892b0;
                font-size: 12px;
            }
            QCheckBox::indicator {
                width: 16px;
                height: 16px;
            }
        """)
        self.show_pass.stateChanged.connect(self.toggle_password)
        container_layout.addWidget(self.show_pass)
        
        container_layout.addSpacing(10)
        
        # Login button
        self.login_btn = QPushButton("🚀 ĐĂNG NHẬP")
        self.login_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #64ffda, stop:1 #00bfa5);
                color: #0a192f;
                border: none;
                border-radius: 10px;
                padding: 15px;
                font-size: 16px;
                font-weight: bold;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #7fffe0, stop:1 #1ad5b7);
            }
            QPushButton:pressed {
                padding: 13px;
            }
        """)
        self.login_btn.clicked.connect(self.attempt_login)
        container_layout.addWidget(self.login_btn)
        
        # Message
        self.message_label = QLabel("")
        self.message_label.setAlignment(Qt.AlignCenter)
        self.message_label.setStyleSheet("color: #ff6b6b; font-size: 13px;")
        container_layout.addWidget(self.message_label)
        
        # Footer
        footer = QLabel("© 2026 SDA System | Version 3.0")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: #495670; font-size: 11px;")
        container_layout.addWidget(footer)
        
        # Enter key
        self.username_input.returnPressed.connect(self.attempt_login)
        self.password_input.returnPressed.connect(self.attempt_login)
        
        # Focus
        self.username_input.setFocus()
    
    def toggle_password(self, state):
        if state == Qt.Checked:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
    
    def attempt_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            self.show_message("⚠️ Vui lòng nhập tên đăng nhập và mật khẩu!", "#ff6b6b")
            return
        
        user_data = self.verify_user(username, password)
        if user_data:
            if not user_data.get("active", True):
                self.show_message("❌ Tài khoản đã bị khóa! Liên hệ Admin.", "#ff6b6b")
                return
            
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
            
            role_display = role_names.get(user_data.get("role", "user"), "User")
            self.show_message(f"✅ Đăng nhập thành công! {role_display}", "#64ffda")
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
            with open(self.users_file, 'r', encoding='utf-8') as f:
                users = json.load(f)
            
            if username in users:
                hashed = hashlib.sha256(password.encode()).hexdigest()
                if hashed == users[username]["password"]:
                    return users[username]
        except:
            pass
        return None
    
    def show_message(self, text, color):
        self.message_label.setText(text)
        self.message_label.setStyleSheet(f"color: {color}; font-size: 13px;")
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
