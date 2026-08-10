# ============================================================
# dynamic_sidebar.py - SIDEBAR ĐỘNG SINH TỪ HUB CONTROL PLANE
# Menu được sinh từ Registry + RBAC + Health + Navigation
# Không hard-code 43 hệ thống.
# ============================================================

from __future__ import annotations

import os
import sys
import importlib
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

# ------------------------------------------------------------
# Singleton ControlPlane từ 10_HUB (an toàn, không crash GUI)
# ------------------------------------------------------------
_control_plane = None


def get_control_plane():
    """Lấy singleton ControlPlane từ 10_HUB (graceful degradation)."""
    global _control_plane
    if _control_plane is not None:
        return _control_plane
    try:
        hub_dir = os.path.join(os.path.dirname(__file__), "..", "10_HUB")
        hub_dir = os.path.abspath(hub_dir)
        if hub_dir not in sys.path:
            sys.path.insert(0, hub_dir)
        mod = importlib.import_module('10_HUB.control_plane')
        _control_plane = mod.ControlPlane(root=os.path.dirname(hub_dir))
        # Bootstrap với fallback từ systems_config
        from .systems_config import SYSTEMS
        _control_plane.bootstrap(fallback_systems=list(SYSTEMS))
    except Exception:
        _control_plane = None
    return _control_plane


# Trạng thái sức khỏe -> icon + màu
_HEALTH_STYLE = {
    "online": ("🟢", "#64ffda"),
    "degraded": ("🟡", "#fdcb6e"),
    "offline": ("🔴", "#ff6b6b"),
    "unknown": ("⚪", "#8892b0"),
}


class DynamicSidebar(QFrame):
    """Sidebar động, sinh menu từ HUB Control Plane."""

    # Signal khi chọn một menu hệ thống
    system_selected = pyqtSignal(str)
    # Signal khi chọn menu đặc biệt (Overview, Dashboard, AI...)
    menu_selected = pyqtSignal(str)

    def __init__(self, user_data=None, parent=None):
        super().__init__(parent)
        self.user_data = user_data or {}
        self.role = self.user_data.get("role", "guest")
        self.cp = get_control_plane()
        self._build()

    # --------------------------------------------------------
    def _build(self):
        self.setFixedWidth(240)
        self.setStyleSheet("""
            QFrame {
                background: #112240;
                border-radius: 10px;
            }
        """)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 15, 10, 15)
        outer.setSpacing(4)

        # ==== Header =====
        header = QLabel("🧭 SDA Navigation")
        header.setStyleSheet("color: #64ffda; font-size: 14px; font-weight: bold; padding: 4px;")
        outer.addWidget(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        content = QWidget()
        content.setStyleSheet("background: transparent;")
        self._menu_layout = QVBoxLayout(content)
        self._menu_layout.setContentsMargins(0, 0, 0, 0)
        self._menu_layout.setSpacing(2)
        scroll.setWidget(content)
        outer.addWidget(scroll, stretch=1)

        # Version
        ver = QLabel("v3.0 | HMPC")
        ver.setAlignment(Qt.AlignCenter)
        ver.setStyleSheet("color: #495670; font-size: 10px; padding: 6px;")
        outer.addWidget(ver)

    # --------------------------------------------------------
    def refresh(self):
        """Xây lại menu từ ControlPlane (RBAC + Health + Navigation)."""
        # Xóa menu cũ
        while self._menu_layout.count():
            item = self._menu_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        # Nếu không có ControlPlane -> fallback menu tĩnh
        if self.cp is None:
            self._build_fallback_menu()
            return

        try:
            sidebar = self.cp.get_sidebar(self.role, include_health=True)
        except Exception:
            self._build_fallback_menu()
            return

        # ==== Overview ====
        overview = sidebar.get("overview", {})
        self._add_menu_item(overview.get("icon", "🏠"), overview.get("label", "Overview"),
                            overview.get("route", "/"), special=True)

        # ==== Các nhóm menu từ navigation ====
        for group in sidebar.get("menu", []):
            label = group.get("label", "")
            icon = group.get("icon", "📁")
            items = group.get("items", [])
            if not items:
                continue
            self._add_group_header(f"{icon} {label}")
            for item in items:
                self._add_menu_item(
                    item.get("icon", "•"),
                    item.get("label", item.get("system_id", "")),
                    item.get("route", ""),
                    system_id=item.get("system_id"),
                    health=item.get("health"),
                )

        self._menu_layout.addStretch()

    # --------------------------------------------------------
    def _add_group_header(self, text):
        lbl = QLabel(text)
        lbl.setStyleSheet("""
            color: #64ffda;
            font-size: 11px;
            font-weight: bold;
            padding: 8px 8px 2px 8px;
            background: transparent;
        """)
        self._menu_layout.addWidget(lbl)

    def _add_menu_item(self, icon, label, route, system_id=None, health=None, special=False):
        btn = QPushButton()
        btn.setCheckable(False)
        btn.setCursor(Qt.PointingHandCursor)

        # Thêm icon sức khỏe nếu có
        status_icon = ""
        if health:
            status_icon = _HEALTH_STYLE.get(health, ("", ""))[0]
        btn.setText(f"{icon} {label} {status_icon}".rstrip())

        btn.setToolTip(f"{label} | {health or 'available'}")
        btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #ccd6f6;
                border: none;
                padding: 9px 10px;
                text-align: left;
                font-size: 12px;
                border-radius: 7px;
            }
            QPushButton:hover {
                background: rgba(100, 255, 218, 0.1);
                color: #64ffda;
            }
            QPushButton:pressed {
                background: rgba(100, 255, 218, 0.2);
            }
        """)

        if system_id:
            btn.clicked.connect(lambda _, sid=system_id: self.system_selected.emit(sid))
        else:
            btn.clicked.connect(lambda _, r=route: self.menu_selected.emit(r))

        self._menu_layout.addWidget(btn)
        return btn

    # --------------------------------------------------------
    def _build_fallback_menu(self):
        """Fallback khi không có ControlPlane: menu tĩnh cơ bản."""
        fallback = [
            ("🏠", "Dashboard"),
            ("🤖", "AI Phân tích"),
            ("💬", "Trợ lý AI"),
            ("🌐", "Hệ thống 43"),
        ]
        for icon, text in fallback:
            btn = QPushButton(f"{icon} {text}")
            btn.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    color: #ccd6f6;
                    border: none;
                    padding: 9px 10px;
                    text-align: left;
                    font-size: 12px;
                    border-radius: 7px;
                }
                QPushButton:hover {
                    background: rgba(100, 255, 218, 0.1);
                    color: #64ffda;
                }
            """)
            btn.clicked.connect(lambda _, r=text: self.menu_selected.emit(r))
            self._menu_layout.addWidget(btn)
        self._menu_layout.addStretch()
