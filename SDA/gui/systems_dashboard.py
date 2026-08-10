# ============================================================
# systems_dashboard.py - DASHBOARD 43 HỆ THỐNG SDA
# Hiển thị 43 hệ thống theo 10 nhóm với trạng thái kết nối
# Phiên bản nâng cấp: AI Health Insights + chi tiết hệ thống
# ============================================================

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from .system_registry import get_registry
from .ai_analysis import get_ai_analysis
from .system_detail import show_system_detail


STATUS_STYLE = {
    "present": ("✅", "#64ffda", "#64ffda"),
    "empty":   ("⚠️", "#fdcb6e", "#fdcb6e"),
    "missing": ("❌", "#ff6b6b", "#ff6b6b"),
}


class SystemCard(QFrame):
    """Thẻ hiển thị một hệ thống"""

    def __init__(self, system, connection_status="Chưa kết nối", registry=None):
        super().__init__()
        self.system = system
        self.connection_status = connection_status
        self.registry = registry
        self._setup_ui()

    def _setup_ui(self):
        status_icon, _, status_color = STATUS_STYLE.get(
            self.system["status"], ("❓", "#8892b0", "#8892b0")
        )
        self.setStyleSheet(f"""
            QFrame {{
                background: #112240;
                border-radius: 10px;
                border: 1px solid #233554;
            }}
            QFrame:hover {{
                border: 1px solid {status_color};
                background: #1a2f5a;
            }}
        """)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip(
            f"<b>{self.system['name']}</b><br>"
            f"Mã: {self.system['code']}<br>"
            f"Mô tả: {self.system['desc']}<br>"
            f"Cổng: {self.system.get('port') or 'N/A'}<br>"
            f"Thư mục: {self.system['path']}"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(6)

        # Row: icon + status
        top_row = QHBoxLayout()
        icon = QLabel(self.system["icon"])
        icon.setStyleSheet("font-size: 24px; background: transparent; border: none;")
        top_row.addWidget(icon)
        top_row.addStretch()
        status = QLabel(status_icon)
        status.setStyleSheet("font-size: 18px; background: transparent; border: none;")
        top_row.addWidget(status)
        layout.addLayout(top_row)

        # Code
        code = QLabel(self.system["code"])
        code.setStyleSheet(f"""
            color: {status_color};
            font-size: 14px;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        layout.addWidget(code)

        # Name
        name = QLabel(self.system["name"])
        name.setStyleSheet("""
            color: #ccd6f6;
            font-size: 11px;
            background: transparent;
            border: none;
        """)
        name.setWordWrap(True)
        layout.addWidget(name)

        # Port / connection
        conn = QLabel(self.connection_status)
        conn.setStyleSheet("""
            color: #495670;
            font-size: 10px;
            background: transparent;
            border: none;
        """)
        layout.addWidget(conn)

    def mousePressEvent(self, a0):
        if a0.button() == Qt.LeftButton:
            self._show_detail()

    def _show_detail(self):
        try:
            show_system_detail(self, self.system, self.registry)
        except Exception:
            QMessageBox.information(
                self, f"Hệ thống {self.system['code']}",
                f"<b>{self.system['icon']} {self.system['name']}</b><br><br>"
                f"<b>Mã:</b> {self.system['code']}<br>"
                f"<b>Mô tả:</b> {self.system['desc']}<br>"
                f"<b>Cổng:</b> {self.system.get('port') or 'N/A'}<br>"
                f"<b>Thư mục:</b> {self.system['path']}<br>"
                f"<b>Trạng thái:</b> {status_text(self.system['status'])}"
            )


def status_text(status):
    return {
        "present": "✅ Sẵn sàng",
        "empty": "⚠️ Thư mục trống",
        "missing": "❌ Thiếu thư mục",
    }.get(status, "❓ Không rõ")


class SystemsDashboard(QWidget):
    """Dashboard tổng hợp 43 hệ thống"""

    def __init__(self, parent=None, user_data=None):
        super().__init__(parent)
        self.user_data = user_data or {}
        self.registry = get_registry()
        self.filter_group = "all"
        self.search_text = ""
        self._setup_ui()
        self.refresh()

    def _setup_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(15, 15, 15, 15)
        root.setSpacing(10)

        # ===== HEADER =====
        header = QHBoxLayout()
        title = QLabel("🌐 HỆ THỐNG 43 SDA")
        title.setStyleSheet("color: #ccd6f6; font-size: 22px; font-weight: bold;")
        header.addWidget(title)
        header.addStretch()

        # Search
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Tìm hệ thống...")
        self.search_input.setFixedWidth(220)
        self.search_input.setStyleSheet("""
            QLineEdit {
                background: #112240;
                color: #ccd6f6;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 13px;
            }
            QLineEdit:focus { border-color: #64ffda; }
        """)
        self.search_input.textChanged.connect(self._on_search)
        header.addWidget(self.search_input)

        refresh_btn = QPushButton("🔄 Làm mới")
        refresh_btn.setStyleSheet("""
            QPushButton {
                background: #112240;
                color: #64ffda;
                border: 1px solid #233554;
                border-radius: 8px;
                padding: 8px 14px;
                font-size: 13px;
            }
            QPushButton:hover { background: #1a2f5a; }
        """)
        refresh_btn.clicked.connect(self.refresh)
        header.addWidget(refresh_btn)
        root.addLayout(header)

        # ===== AI HEALTH INSIGHTS (mới) =====
        self.ai_insights_box = QFrame()
        self.ai_insights_box.setStyleSheet("""
            QFrame {
                background: rgba(100,255,218,0.05);
                border: 1px solid #64ffda;
                border-radius: 8px;
            }
        """)
        ai_lay = QVBoxLayout(self.ai_insights_box)
        ai_lay.setContentsMargins(12, 8, 12, 8)
        ai_lay.setSpacing(4)
        ai_title = QLabel("🧠 AI Health Insights")
        ai_title.setStyleSheet("color: #64ffda; font-size: 13px; font-weight: bold; background: transparent;")
        ai_lay.addWidget(ai_title)
        self.ai_insights_label = QLabel("Đang phân tích...")
        self.ai_insights_label.setWordWrap(True)
        self.ai_insights_label.setTextFormat(Qt.RichText)
        self.ai_insights_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.ai_insights_label.setStyleSheet("color: #ccd6f6; font-size: 12px; background: transparent;")
        ai_lay.addWidget(self.ai_insights_label)
        root.addWidget(self.ai_insights_box)

        # ===== STATS =====
        self.stats_row = QWidget()
        self.stats_layout = QHBoxLayout(self.stats_row)
        self.stats_layout.setContentsMargins(0, 0, 0, 0)
        self.stats_layout.setSpacing(10)
        root.addWidget(self.stats_row)

        # ===== GROUP FILTER =====
        self.filter_row = QWidget()
        self.filter_layout = QHBoxLayout(self.filter_row)
        self.filter_layout.setContentsMargins(0, 0, 0, 0)
        self.filter_layout.setSpacing(6)
        root.addWidget(self.filter_row)

        # ===== SCROLL AREA (cards) =====
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        self.grid_container = QWidget()
        self.grid_layout = QVBoxLayout(self.grid_container)
        self.grid_layout.setContentsMargins(0, 0, 0, 0)
        self.grid_layout.setSpacing(0)
        self.scroll_area.setWidget(self.grid_container)

        root.addWidget(self.scroll_area, stretch=1)

        # ===== STATUS BAR =====
        self.summary_label = QLabel("")
        self.summary_label.setStyleSheet(
            "color: #64ffda; font-size: 13px; padding: 8px; background: #112240; border-radius: 8px;"
        )
        root.addWidget(self.summary_label)

    # ===== AI HEALTH INSIGHTS =====
    def _render_ai_insights(self, stats):
        try:
            ai = get_ai_analysis()
            health = ai.analyze_system_health(stats)
            score = health.get("health_score", 0)
            score_color = "#64ffda" if score >= 70 else ("#fdcb6e" if score >= 40 else "#ff6b6b")
            insights = health.get("insights", [])
            html = (
                f"🏆 <b>Sức khỏe:</b> <span style='color:{score_color};font-size:16px;'>{score}%</span>"
                + "".join(f" &nbsp;• {ins}" for ins in insights)
            )
            self.ai_insights_label.setText(html)
        except Exception:
            self.ai_insights_label.setText("ℹ️ Không thể phân tích sức khỏe hệ thống lúc này.")

    # ===== STATS =====
    def _render_stats(self, stats):
        while self.stats_layout.count():
            item = self.stats_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        cards = [
            ("📊", "Tổng", str(stats["total"]), "#64ffda"),
            ("✅", "Sẵn sàng", str(stats["present"]), "#64ffda"),
            ("⚠️", "Trống", str(stats["empty"]), "#fdcb6e"),
            ("❌", "Thiếu", str(stats["missing"]), "#ff6b6b"),
            ("🔌", "Online", str(stats["online"]), "#a8d8f6"),
        ]
        for icon, label, value, color in cards:
            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background: #112240;
                    border-radius: 10px;
                    border: 1px solid #233554;
                }
            """)
            cl = QHBoxLayout(card)
            cl.setContentsMargins(10, 8, 10, 8)
            icon_lbl = QLabel(icon)
            icon_lbl.setStyleSheet("font-size: 20px; background: transparent; border: none;")
            cl.addWidget(icon_lbl)
            col = QVBoxLayout()
            val_lbl = QLabel(value)
            val_lbl.setStyleSheet(f"color: {color}; font-size: 18px; font-weight: bold; background: transparent; border: none;")
            name_lbl = QLabel(label)
            name_lbl.setStyleSheet("color: #8892b0; font-size: 11px; background: transparent; border: none;")
            col.addWidget(val_lbl)
            col.addWidget(name_lbl)
            cl.addLayout(col)
            cl.addStretch()
            self.stats_layout.addWidget(card)

        self.stats_layout.addStretch()

    # ===== FILTERS =====
    def _render_filters(self, groups):
        while self.filter_layout.count():
            item = self.filter_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        self.filter_buttons = {}
        all_btn = QPushButton("🌐 Tất cả")
        all_btn.setCheckable(True)
        all_btn.setChecked(True)
        all_btn.clicked.connect(lambda: self._set_filter("all"))
        all_btn.setStyleSheet(self._filter_btn_style(True))
        all_btn.setProperty("active", True)
        self.filter_layout.addWidget(all_btn)
        self.filter_buttons["all"] = all_btn

        for gkey, gdata in sorted(groups.items(), key=lambda x: list(groups.keys()).index(x[0])):
            count = sum(1 for s in self.registry.get_all() if s["group"] == gkey)
            btn = QPushButton(f"{gdata['icon']} {gdata['name']} ({count})")
            btn.setCheckable(True)
            btn.clicked.connect(lambda checked, g=gkey: self._set_filter(g))
            btn.setStyleSheet(self._filter_btn_style(False))
            btn.setProperty("active", False)
            self.filter_layout.addWidget(btn)
            self.filter_buttons[gkey] = btn

        self.filter_layout.addStretch()

    def _filter_btn_style(self, active):
        base = """
            QPushButton {
                background: #112240;
                color: #8892b0;
                border: 1px solid #233554;
                border-radius: 15px;
                padding: 6px 12px;
                font-size: 11px;
            }
            QPushButton:hover { background: #1a2f5a; color: #ccd6f6; }
        """
        if active:
            base = base.replace("background: #112240;", "background: #1a2f5a;")
            base = base.replace("color: #8892b0;", "color: #64ffda;")
        return base

    def _set_filter(self, group):
        self.filter_group = group
        for key, btn in self.filter_buttons.items():
            active = key == group
            btn.setChecked(active)
            btn.setProperty("active", active)
            btn.setStyleSheet(self._filter_btn_style(active))
        self._render_cards()

    def _on_search(self, text):
        self.search_text = text.strip().lower()
        self._render_cards()

    # ===== CARDS =====
    def refresh(self):
        stats = self.registry.refresh()
        self.current_stats = stats
        groups = self.registry.get_groups()
        self._render_stats(stats)
        self._render_ai_insights(stats)
        self._render_filters(groups)
        self._render_cards()

    def _render_cards(self):
        while self.grid_layout.count():
            item = self.grid_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        systems = self.registry.get_all()

        if self.filter_group != "all":
            systems = [s for s in systems if s["group"] == self.filter_group]

        if self.search_text:
            systems = [
                s for s in systems
                if self.search_text in s["code"].lower()
                or self.search_text in s["name"].lower()
                or self.search_text in s["desc"].lower()
            ]

        if not systems:
            empty = QLabel("🔍 Không tìm thấy hệ thống nào phù hợp")
            empty.setStyleSheet("color: #495670; font-size: 16px; padding: 40px;")
            empty.setAlignment(Qt.AlignCenter)
            self.grid_layout.addWidget(empty)
            self.summary_label.setText("0 hệ thống hiển thị")
            return

        current_group = self.filter_group
        if current_group == "all":
            groups = self.registry.get_groups()
            ordered = sorted(set(s["group"] for s in systems),
                             key=lambda g: list(groups.keys()).index(g))
            for gkey in ordered:
                gdata = groups[gkey]
                g_systems = [s for s in systems if s["group"] == gkey]
                self._add_group_section(gdata, g_systems)
        else:
            gdata = self.registry.get_groups().get(current_group)
            if gdata:
                self._add_group_section(gdata, systems)

        self.summary_label.setText(
            f"✅ Đang hiển thị {len(systems)}/{self.current_stats['total']} hệ thống "
            f"(Sẵn sàng: {self.current_stats['present']} | Online: {self.current_stats['online']})"
        )

    def _add_group_section(self, gdata, systems):
        header = QLabel(f"{gdata['icon']} {gdata['name']} ({len(systems)})")
        header.setStyleSheet(f"""
            color: {gdata['color']};
            font-size: 15px;
            font-weight: bold;
            padding: 8px;
            background: rgba(100, 255, 218, 0.05);
            border-radius: 8px;
        """)
        self.grid_layout.addWidget(header)

        container = QWidget()
        cards_layout = QGridLayout(container)
        cards_layout.setContentsMargins(0, 5, 0, 15)
        cards_layout.setSpacing(10)

        for i, system in enumerate(systems):
            row = i // 3
            col = i % 3
            sock_status = "🟢 Online" if system.get("online") else "⚪ Offline"
            card = SystemCard(system, connection_status=sock_status, registry=self.registry)
            cards_layout.addWidget(card, row, col)

        cards_layout.setColumnStretch(0, 1)
        cards_layout.setColumnStretch(1, 1)
        cards_layout.setColumnStretch(2, 1)

        self.grid_layout.addWidget(container)
