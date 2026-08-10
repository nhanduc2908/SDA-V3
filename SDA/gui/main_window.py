# ============================================================
# main_window.py - CUA SO CHINH SDA
# Phien ban nang cap: AI Dashboard, AI Assistant + Dynamic Sidebar (HMPC)
# ============================================================

import os
import sys
import json
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from .systems_dashboard import SystemsDashboard
from .ai_dashboard import AIDashboard
from .ai_assistant import get_assistant, ROLE_GUIDE
from .ai_analysis import get_ai_analysis
from .dynamic_sidebar import DynamicSidebar
from path_manager import get_path_manager
_pm = get_path_manager()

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

# Mau nen dong bo
ACCENT = "#64ffda"
PANEL = "#112240"
BORDER = "#233554"
TEXT = "#ccd6f6"
MUTED = "#8892b0"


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
        self.setGeometry(100, 100, 1180, 720)
        self.setStyleSheet("QMainWindow { background: #0a192f; }")

        self.init_ui()
        self.center_window()
        self.setup_permissions()

    def center_window(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)

    # ============================================================
    # UI CHINH
    # ============================================================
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
            ("🤖", "AI Phân tích", "ai"),
            ("💬", "Trợ lý AI", "assistant"),
            ("📊", "Báo cáo", "reports"),
            ("👥", "Người dùng", "users"),
            ("🌐", "Hệ thống 43", "systems"),
            ("⚙️", "Cài đặt", "settings"),
            ("❓", "Trợ giúp", "help"),
        ]

        self.menu_buttons = []
        for icon, text, menu_name in menus:
            btn = QPushButton(f"{icon} {text}")
            btn.setProperty("menu_name", menu_name)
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
            btn.clicked.connect(lambda checked, n=menu_name: self.menu_clicked(n))
            sidebar_layout.addWidget(btn)
            self.menu_buttons.append(btn)

        sidebar_layout.addSpacing(10)

        # ===== Dynamic Sidebar (HMPC Control Plane) =====
        try:
            self.dynamic_sidebar = DynamicSidebar(user_data=self.user_data)
            self.dynamic_sidebar.system_selected.connect(self._on_dynamic_system_selected)
            self.dynamic_sidebar.menu_selected.connect(self._on_dynamic_menu_selected)
            sidebar_layout.addWidget(self.dynamic_sidebar)
        except Exception:
            self.dynamic_sidebar = None

        version = QLabel("v3.0.0 | HMPC")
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
            "ai": self.create_ai,
            "assistant": self.create_assistant,
            "reports": self.create_reports,
            "users": self.create_users,
            "systems": self.create_systems,
            "settings": self.create_settings,
            "help": self.create_help,
        }

        self.page_widgets = {}
        for page_name, create_func in pages.items():
            widget = create_func()
            self.content_area.addWidget(widget)
            self.page_widgets[page_name] = widget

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
        status.showMessage("✅ Sẵn sàng | AI: Kích hoạt | Role: %s | Level: %d/10" % (self.role_display, self.role_level))

    # ============================================================
    # PHAN QUYEN
    # ============================================================
    def setup_permissions(self):
        permissions = {
            "super_admin": ["dashboard", "ai", "assistant", "reports", "users", "systems", "settings", "help"],
            "system_admin": ["dashboard", "ai", "assistant", "reports", "users", "systems", "settings", "help"],
            "security_admin": ["dashboard", "ai", "assistant", "reports", "users", "systems", "help"],
            "dba": ["dashboard", "ai", "assistant", "reports", "systems", "settings", "help"],
            "operations_manager": ["dashboard", "ai", "assistant", "reports", "systems", "help"],
            "team_leader": ["dashboard", "ai", "assistant", "reports", "systems", "help"],
            "analyst": ["dashboard", "ai", "assistant", "reports", "systems", "help"],
            "operator": ["dashboard", "ai", "assistant", "systems", "help"],
            "user": ["dashboard", "ai", "assistant", "systems", "help"],
            "guest": ["dashboard", "systems"]
        }

        allowed = permissions.get(self.role, ["dashboard"])
        for btn in self.menu_buttons:
            menu_name = btn.property("menu_name")
            if menu_name not in allowed:
                btn.setEnabled(False)
                btn.setToolTip("Bạn không có quyền truy cập tính năng này")

    # ============================================================
    # TRANG
    # ============================================================
    def create_systems(self):
        """Trang Hệ thống 43 SDA"""
        return SystemsDashboard(self, user_data=self.user_data)

    def create_ai(self):
        """Trang AI Phân tích dữ liệu"""
        return AIDashboard(self, user_data=self.user_data)

    def create_assistant(self):
        """Trợ lý AI thông minh."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("💬 Trợ lý AI SDA")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)

        sub = QLabel("Hỏi tôi về vai trò, quyền hạn, 43 hệ thống, cách dùng AI Phân tích...")
        sub.setStyleSheet("color: #8892b0; font-size: 13px;")
        layout.addWidget(sub)

        # Chat area
        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        self.chat_area.setStyleSheet(f"""
            QTextEdit {{
                background: #112240;
                color: #ccd6f6;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 12px;
                font-size: 13px;
            }}
        """)
        layout.addWidget(self.chat_area, stretch=1)

        # Quick buttons
        quick_row = QHBoxLayout()
        quick_questions = [
            ("🔑 Vai trò của tôi", "Vai trò của tôi là gì?"),
            ("📘 Hướng dẫn", "Hướng dẫn tôi sử dụng hệ thống"),
            ("🌐 Giới thiệu 43 hệ thống", "Giới thiệu về 43 hệ thống"),
            ("🤖 Cách dùng AI", "Cách dùng AI phân tích dữ liệu"),
        ]
        for label, q in quick_questions:
            btn = QPushButton(label)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background: #112240;
                    color: #64ffda;
                    border: 1px solid #233554;
                    border-radius: 15px;
                    padding: 6px 12px;
                    font-size: 11px;
                }}
                QPushButton:hover {{ background: #1a2f5a; }}
            """)
            btn.clicked.connect(lambda _, query=q: self._ask_assistant(query))
            quick_row.addWidget(btn)
        quick_row.addStretch()
        layout.addLayout(quick_row)

        # Input
        input_row = QHBoxLayout()
        self.assistant_input = QLineEdit()
        self.assistant_input.setPlaceholderText("Nhập câu hỏi của bạn...")
        self.assistant_input.setStyleSheet(f"""
            QLineEdit {{
                background: #112240;
                color: #ccd6f6;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 13px;
            }}
            QLineEdit:focus {{ border-color: #64ffda; }}
        """)
        self.assistant_input.returnPressed.connect(lambda: self._ask_assistant(self.assistant_input.text()))
        input_row.addWidget(self.assistant_input, stretch=1)

        send_btn = QPushButton("🚀 Gửi")
        send_btn.setStyleSheet("""
            QPushButton {
                background: #64ffda;
                color: #0a192f;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover { background: #7fffe0; }
        """)
        send_btn.clicked.connect(lambda: self._ask_assistant(self.assistant_input.text()))
        input_row.addWidget(send_btn)
        layout.addLayout(input_row)

        # Gửi lời chào
        QTimer.singleShot(100, self._greet_assistant)
        return widget

    def _greet_assistant(self):
        try:
            assistant = get_assistant(self.user_data)
            for msg in assistant.greeting():
                self._append_chat(msg["sender"], msg["text"])
        except Exception:
            self._append_chat("ai", "Xin chào! Tôi là Trợ lý AI SDA. Bạn cần giúp gì?")

    def _append_chat(self, sender, text):
        if not hasattr(self, "chat_area"):
            return
        if sender == "user":
            block = f"<div style='color:#64ffda;'><b>👤 Bạn:</b></div><div style='color:#ccd6f6;'>{text}</div><br>"
        else:
            block = f"<div style='color:#a8d8f6;'><b>🤖 Trợ lý AI:</b></div><div style='color:#ccd6f6;'>{text}</div><br>"
        self.chat_area.append(block)
        self.chat_area.verticalScrollBar().setValue(self.chat_area.verticalScrollBar().maximum())

    def _ask_assistant(self, text):
        if not text or not text.strip():
            return
        self._append_chat("user", text)
        self.assistant_input.clear()
        try:
            assistant = get_assistant(self.user_data)
            for msg in assistant.respond(text):
                self._append_chat("ai", msg["text"])
        except Exception as e:
            self._append_chat("ai", "Xin lỗi, tôi gặp sự cố khi xử lý. Vui lòng thử lại. (%s)" % str(e))

    # ============================================================
    # DASHBOARD thong minh
    # ============================================================
    def create_dashboard(self):
        widget = QWidget()
        widget.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("📊 Dashboard")
        title.setStyleSheet("color: #ccd6f6; font-size: 24px; font-weight: bold;")
        layout.addWidget(title)

        # The thong ke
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
                    border: 1px solid #233554;
                }}
            """)
            card_layout = QVBoxLayout(card)
            icon_label = QLabel(icon)
            icon_label.setStyleSheet("font-size: 32px; background: transparent; border: none;")
            card_layout.addWidget(icon_label)
            val_label = QLabel(value)
            val_label.setStyleSheet(f"color: {color}; font-size: 28px; font-weight: bold; background: transparent; border: none;")
            card_layout.addWidget(val_label)
            name_label = QLabel(label)
            name_label.setStyleSheet("color: #8892b0; font-size: 14px; background: transparent; border: none;")
            card_layout.addWidget(name_label)
            stats_layout.addWidget(card)
        layout.addLayout(stats_layout)

        # AI Insights
        ai_box = QFrame()
        ai_box.setStyleSheet("""
            QFrame {
                background: rgba(100,255,218,0.05);
                border: 1px solid #64ffda;
                border-radius: 10px;
                padding: 8px;
            }
        """)
        ai_lay = QVBoxLayout(ai_box)
        ai_lay.setContentsMargins(12, 10, 12, 10)
        ai_title = QLabel("🧠 AI Insights & Gợi ý cho bạn")
        ai_title.setStyleSheet("color: #64ffda; font-size: 14px; font-weight: bold; background: transparent;")
        ai_lay.addWidget(ai_title)
        self.dash_insights = QLabel("")
        self.dash_insights.setWordWrap(True)
        self.dash_insights.setTextFormat(Qt.RichText)
        self.dash_insights.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.dash_insights.setStyleSheet("color: #ccd6f6; font-size: 13px; background: transparent;")
        ai_lay.addWidget(self.dash_insights)
        layout.addWidget(ai_box)

        # Chao mung + goi y nhanh
        name = self.user_data.get("fullname", "User")
        welcome = QLabel("👋 Chào mừng %s (%s)!" % (name, self.role_display))
        welcome.setStyleSheet("color: %s; font-size: 18px; padding: 6px;" % self.role_color)
        layout.addWidget(welcome)

        # Nut chuyen nhanh
        quick_row = QHBoxLayout()
        quick_btn1 = QPushButton("🤖 Mở AI Phân tích")
        quick_btn1.setStyleSheet(f"""
            QPushButton {{
                background: #112240;
                color: #64ffda;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 10px 16px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{ background: #1a2f5a; }}
        """)
        quick_btn1.clicked.connect(lambda: self.menu_clicked("ai"))
        quick_row.addWidget(quick_btn1)

        quick_btn2 = QPushButton("💬 Mở Trợ lý AI")
        quick_btn2.setStyleSheet(f"""
            QPushButton {{
                background: #112240;
                color: #a8d8f6;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 10px 16px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{ background: #1a2f5a; }}
        """)
        quick_btn2.clicked.connect(lambda: self.menu_clicked("assistant"))
        quick_row.addWidget(quick_btn2)

        quick_btn3 = QPushButton("🌐 Hệ thống 43")
        quick_btn3.setStyleSheet(f"""
            QPushButton {{
                background: #112240;
                color: #fdcb6e;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 10px 16px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{ background: #1a2f5a; }}
        """)
        quick_btn3.clicked.connect(lambda: self.menu_clicked("systems"))
        quick_row.addWidget(quick_btn3)
        quick_row.addStretch()
        layout.addLayout(quick_row)

        layout.addStretch()

        # Tai AI insights
        QTimer.singleShot(200, self._load_dash_insights)
        return widget

    def _load_dash_insights(self):
        try:
            from .system_registry import get_registry
            registry = get_registry()
            stats = registry.refresh()
            ai = get_ai_analysis()
            health = ai.analyze_system_health(stats)
            score = health.get("health_score", 0)
            score_color = "#64ffda" if score >= 70 else ("#fdcb6e" if score >= 40 else "#ff6b6b")
            insights = health.get("insights", [])
            role_tip = ROLE_GUIDE.get(self.role, {"tips": ["Dùng AI Phân tích để khai thác dữ liệu."]})
            first_tip = role_tip["tips"][0] if role_tip.get("tips") else ""
            html = (
                f"🏆 <b>Sức khỏe hệ thống:</b> <span style='color:{score_color};font-size:18px;'>{score}%</span><br>"
                + "".join(f"&nbsp;• {ins}<br>" for ins in insights)
                + f"<br>💡 <b>Gợi ý cho bạn:</b> {first_tip}"
            )
            self.dash_insights.setText(html)
        except Exception as e:
            self.dash_insights.setText("ℹ️ Không thể tải AI insights lúc này. (%s)" % str(e))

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
            with open(str(_pm.get_path("users.json")), "r", encoding="utf-8-sig") as f:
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
        except Exception:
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
        🤖 <b>AI Phân tích:</b> Xử lý văn bản & số liệu thông minh<br>
        💬 <b>Trợ lý AI:</b> Hỗ trợ trực tiếp theo vai trò<br>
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

    # ============================================================
    # DYNAMIC SIDEBAR HANDLERS
    # ============================================================
    def _on_dynamic_system_selected(self, system_id):
        """Khi chọn một hệ thống trong sidebar động."""
        # Mở trang Hệ thống 43 và focus vào hệ thống
        if "systems" in self.page_widgets:
            self.content_area.setCurrentWidget(self.page_widgets["systems"])
        # Có thể hiển thị chi tiết hệ thống
        try:
            from .system_registry import get_registry
            from .system_detail import show_system_detail
            registry = get_registry()
            system = registry.get_by_code(system_id)
            if system:
                show_system_detail(self, system, registry)
        except Exception:
            QMessageBox.information(self, "Hệ thống", f"Đã chọn hệ thống: {system_id}")

    def _on_dynamic_menu_selected(self, route):
        """Khi chọn menu đặc biệt trong sidebar động."""
        route_map = {
            "/": "dashboard",
            "/dashboard": "dashboard",
            "/ai": "ai",
            "/assistant": "assistant",
            "/reports": "reports",
            "/users": "users",
            "/systems": "systems",
            "/settings": "settings",
            "/help": "help",
        }
        page = route_map.get(route, "dashboard")
        if page in self.page_widgets:
            self.content_area.setCurrentWidget(self.page_widgets[page])

    def logout(self):
        reply = QMessageBox.question(self, "Xác nhận", "Bạn có chắc muốn đăng xuất?",
            QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.close()
            os.execl(sys.executable, sys.executable, *sys.argv)
