# ============================================================
# ai_dashboard.py - DASHBOARD AI PHÂN TÍCH DỮ LIỆU
# 3 tab: Phân tích văn bản / Phân tích số liệu / Sức khỏe AI
# Dùng matplotlib để vẽ biểu đồ trực quan, bkết nối AI an toàn
# ============================================================
"""
AI Dashboard - Widget phân tích dữ liệu có AI cho GUI SDA.

- Tab 1: Phân tích văn bản (NLP, sentiment, entities, keywords, summary)
- Tab 2: Phân tích số liệu (thống kê, trend, forecast, anomaly + biểu đồ)
- Tab 3: Sức khỏe AI (trạng thái engine + insight hệ thống)

Mọi lỗi AI đều được bọc trong try/except -> hiện thông báo, không crash.
"""

from __future__ import annotations

import os
import sys

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

import matplotlib
matplotlib.use("Qt5Agg")

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from .ai_analysis import get_ai_analysis

# ===== Màu nền tối đồng bộ với GUI =====
DARK_BG = "#0a192f"
PANEL_BG = "#112240"
BORDER = "#233554"
TEXT = "#ccd6f6"
MUTED = "#8892b0"
ACCENT = "#64ffda"


def _make_button(text, accent=True, checkable=False):
    btn = QPushButton(text)
    btn.setCheckable(checkable)
    btn.setStyleSheet(f"""
        QPushButton {{
            background: {'#1a2f5a' if accent else '#112240'};
            color: {ACCENT if accent else TEXT};
            border: 1px solid {BORDER};
            border-radius: 6px;
            padding: 8px 14px;
            font-size: 12px;
            font-weight: bold;
        }}
        QPushButton:hover {{ background: #1a2f5a; }}
    """)
    return btn


class _MetricCard(QFrame):
    """Thẻ chỉ số nhỏ."""

    def __init__(self, icon, label, color=ACCENT):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background: {PANEL_BG};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}
        """)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(10, 8, 10, 8)
        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet("font-size: 20px; background: transparent; border: none;")
        lay.addWidget(icon_lbl)
        col = QVBoxLayout()
        col.setSpacing(0)
        self.value = QLabel("--")
        self.value.setStyleSheet(f"color: {color}; font-size: 18px; font-weight: bold; background: transparent; border: none;")
        col.addWidget(self.value)
        self.label = QLabel(label)
        self.label.setStyleSheet(f"color: {MUTED}; font-size: 10px; background: transparent; border: none;")
        col.addWidget(self.label)
        lay.addLayout(col)
        lay.addStretch()


class _ResultsPanel(QScrollArea):
    """Khung kết quả HTML cuộn được."""

    def __init__(self):
        super().__init__()
        self.setWidgetResizable(True)
        self.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        self.container = QWidget()
        self.container.setStyleSheet("background: transparent;")
        self._lay = QVBoxLayout(self.container)
        self._lay.setContentsMargins(5, 5, 5, 5)
        self.setWidget(self.container)
        self._html = QLabel("")
        self._html.setTextFormat(Qt.RichText)
        self._html.setWordWrap(True)
        self._html.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self._html.setStyleSheet("background: transparent;")
        self._lay.addWidget(self._html)
        self._lay.addStretch()

    def set_html(self, html):
        self._html.setText(html)
        self._html.setMinimumHeight(self._html.sizeHint().height())


class AIDashboard(QWidget):
    """Widget AI phân tích dữ liệu đầu vào."""

    def __init__(self, parent=None, user_data=None):
        super().__init__(parent)
        self.user_data = user_data or {}
        self.analysis = get_ai_analysis()
        self._setup_ui()
        # Hiển thị trạng thái AI trong tab sức khỏe
        self._refresh_health()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        # ===== HEADER =====
        header = QHBoxLayout()
        title = QLabel("🤖 AI PHÂN TÍCH DỮ LIỆU")
        title.setStyleSheet(f"color: {TEXT}; font-size: 22px; font-weight: bold;")
        header.addWidget(title)
        header.addStretch()
        self.ai_badge = QLabel("")
        self.ai_badge.setStyleSheet(f"""
            QLabel {{
                color: {ACCENT};
                background: rgba(100,255,218,0.1);
                border-radius: 12px;
                padding: 4px 12px;
                font-size: 11px;
                font-weight: bold;
            }}
        """)
        header.addWidget(self.ai_badge)
        layout.addLayout(header)

        # ===== TABS =====
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{
                border: 1px solid {BORDER};
                border-radius: 8px;
                background: {PANEL_BG};
            }}
            QTabBar::tab {{
                background: {PANEL_BG};
                color: {MUTED};
                padding: 10px 20px;
                margin-right: 2px;
                border: 1px solid {BORDER};
                border-bottom: none;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-size: 13px;
                font-weight: bold;
            }}
            QTabBar::tab:selected {{
                background: #1a2f5a;
                color: {ACCENT};
            }}
            QTabBar::tab:hover {{ color: {TEXT}; }}
        """)

        self.tabs.addTab(self._build_text_tab(), "📝 Phân tích văn bản")
        self.tabs.addTab(self._build_number_tab(), "📊 Phân tích số liệu")
        self.tabs.addTab(self._build_health_tab(), "🩺 Sức khỏe AI & Hệ thống")

        layout.addWidget(self.tabs, stretch=1)
        self._update_ai_badge()

    def _update_ai_badge(self):
        if self.analysis.is_ai_available:
            self.ai_badge.setText("🧠 AI Engine: Kích hoạt")
        else:
            self.ai_badge.setText("⚡ Chế độ cơ bản (không có AI)")
            self.ai_badge.setStyleSheet(self.ai_badge.styleSheet())

    # ==================================================================
    # TAB 1: PHÂN TÍCH VĂN BẢN
    # ==================================================================
    def _build_text_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText(
            "Nhập văn bản để phân tích AI... (cảm xúc, thực thể, từ khóa, tóm tắt)"
        )
        self.text_input.setStyleSheet(f"""
            QTextEdit {{
                background: {DARK_BG};
                color: {TEXT};
                border: 1px solid {BORDER};
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
            }}
            QTextEdit:focus {{ border-color: {ACCENT}; }}
        """)
        self.text_input.setFixedHeight(130)
        layout.addWidget(self.text_input)

        btn_row = QHBoxLayout()
        analyze_btn = _make_button("🚀 Phân tích văn bản")
        analyze_btn.clicked.connect(self._run_text_analysis)
        btn_row.addWidget(analyze_btn)
        sample_btn = _make_button("📋 Mẫu văn bản", accent=False)
        sample_btn.clicked.connect(self._load_sample_text)
        btn_row.addWidget(sample_btn)
        clear_btn = _make_button("🗑️ Xóa", accent=False)
        clear_btn.clicked.connect(self.text_input.clear)
        btn_row.addWidget(clear_btn)
        btn_row.addStretch()
        layout.addLayout(btn_row)

        # Kết quả
        self.text_stats_row = QWidget()
        self.text_stats_lay = QHBoxLayout(self.text_stats_row)
        self.text_stats_lay.setContentsMargins(0, 0, 0, 0)
        self.text_stats_lay.setSpacing(8)
        layout.addWidget(self.text_stats_row)

        self.text_results = _ResultsPanel()
        layout.addWidget(self.text_results, stretch=1)
        return tab

    def _load_sample_text(self):
        self.text_input.setText(
            "Hệ thống SDA hoạt động tốt và hiệu quả trong năm 2026. "
            "Chúng tôi đã triển khai thành công 43 hệ thống nhỏ tích hợp. "
            "Tuy nhiên một số hệ thống gặp lỗi kết nối nên cần khắc phục "
            "ngay lập tức. Nhóm kỹ thuật đang làm việc rất tích cực. "
            "Liên hệ admin@sda.com hoặc điện thoại 0987654321 để hỗ trợ."
        )

    def _run_text_analysis(self):
        text = self.text_input.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "Chưa có dữ liệu", "Vui lòng nhập văn bản để phân tích.")
            self._show_text_result("⚠️ Vui lòng nhập văn bản.")
            return

        try:
            result = self.analysis.analyze_text(text)
            self._render_text_result(result)
            self._render_text_stats(result)
        except Exception as e:  # noqa: BLE001
            self._show_text_result(f"❌ Lỗi phân tích: {e}")

    def _render_text_stats(self, result):
        # Xóa nội dung cũ
        while self.text_stats_lay.count():
            item = self.text_stats_lay.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        stats = result.get("stats", {})
        cards = [
            ("📄", f"{stats.get('word_count', 0)} từ", "Số từ"),
            ("📃", f"{stats.get('sentence_count', 0)} câu", "Số câu"),
            ("🔤", f"{stats.get('unique_words', 0)} từ khác nhau", "Từ duy nhất"),
            ("🎯", self._sentiment_emoji(result.get("sentiment", {})), "Cảm xúc"),
            ("🔑", f"{result.get('keywords', {}).get('unique_keywords', 0)} từ khóa", "Từ khóa"),
            ("🧠", "AI" if result.get("ai_used") else "Cơ bản", "Công cụ"),
        ]
        for icon, val, label in cards:
            card = _MetricCard(icon, label)
            card.value.setText(val)
            self.text_stats_lay.addWidget(card)
        self.text_stats_lay.addStretch()

    def _render_text_result(self, result):
        s = result.get("sentiment", {})
        senti = s.get("sentiment", "neutral")
        senti_emoji = {"positive": "😊", "negative": "😞", "neutral": "😐"}.get(senti, "😐")
        senti_color = {"positive": ACCENT, "negative": "#ff6b6b", "neutral": "#fdcb6e"}.get(senti, MUTED)

        kws = result.get("keywords", {}).get("keywords", [])[:8]
        kw_list = "".join(
            f"<span style='background:{PANEL_BG};border-radius:4px;padding:2px 6px;margin:2px;'>"
            f"{w} ({c})</span>" for w, c in kws
        ) or "Không có từ khóa nổi bật"

        entities = result.get("entities", {})
        ent_list = entities.get("entities", [])[:8]
        ent_html = "<br>".join(
            f"&nbsp;• <b style='color:{ACCENT}'>{e.get('type')}:</b> {e.get('value')}"
            for e in ent_list
        ) or "Không phát hiện thực thể"

        summary = result.get("summary", {}).get("summary", "")

        html = f"""
        <div style='color:{TEXT}; font-size:13px;'>
            <h3 style='color:{ACCENT}; margin:0 0 10px 0;'>{self._sentiment_emoji(s)} Phân tích cảm xúc</h3>
            <p>Cảm xúc: <span style='color:{senti_color};font-weight:bold;font-size:15px;'>
                {senti_emoji} {senti.upper()}</span> | Score: <b>{round(s.get('score', 0), 2)}</b></p>

            <h3 style='color:{ACCENT}; margin:15px 0 10px 0;'>🔑 Từ khóa nổi bật</h3>
            <p>{kw_list}</p>

            <h3 style='color:{ACCENT}; margin:15px 0 10px 0;'>📇 Thực thể phát hiện</h3>
            <p>{ent_html}</p>

            <h3 style='color:{ACCENT}; margin:15px 0 10px 0;'>📌 Tóm tắt</h3>
            <p style='color:{MUTED};'>{summary or 'Nội dung ngắn, không cần tóm tắt.'}</p>
        </div>
        """
        self._show_text_result(html)

    def _sentiment_emoji(self, s):
        senti = s.get("sentiment", "neutral")
        return {"positive": "😊", "negative": "😞", "neutral": "😐"}.get(senti, "😐")

    def _show_text_result(self, html):
        self.text_results.set_html(html)

    # ==================================================================
    # TAB 2: PHÂN TÍCH SỐ LIỆU
    # ==================================================================
    def _build_number_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # Nhập số liệu
        input_row = QHBoxLayout()
        input_row.addWidget(QLabel("📥 Nhập số liệu (phân cách bằng dấu phẩy hoặc xuống dòng):"))
        input_row.addStretch()
        layout.addLayout(input_row)

        self.num_input = QTextEdit()
        self.num_input.setPlaceholderText(
            "Ví dụ: 10, 12, 15, 14, 20, 22, 25, 24, 30, 28\n"
            "Hoặc mỗi số một dòng:\n10\n12\n15\n..."
        )
        self.num_input.setStyleSheet(f"""
            QTextEdit {{
                background: {DARK_BG};
                color: {TEXT};
                border: 1px solid {BORDER};
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
            }}
            QTextEdit:focus {{ border-color: {ACCENT}; }}
        """)
        self.num_input.setFixedHeight(110)
        layout.addWidget(self.num_input)

        btn_row = QHBoxLayout()
        analyze_btn = _make_button("📊 Phân tích số liệu")
        analyze_btn.clicked.connect(self._run_number_analysis)
        btn_row.addWidget(analyze_btn)
        sample_btn = _make_button("📋 Mẫu số liệu", accent=False)
        sample_btn.clicked.connect(self._load_sample_numbers)
        btn_row.addWidget(sample_btn)
        clear_btn = _make_button("🗑️ Xóa", accent=False)
        clear_btn.clicked.connect(self.num_input.clear)
        btn_row.addWidget(clear_btn)
        btn_row.addStretch()
        layout.addLayout(btn_row)

        # Thẻ chỉ số
        self.num_stats_row = QWidget()
        self.num_stats_lay = QHBoxLayout(self.num_stats_row)
        self.num_stats_lay.setContentsMargins(0, 0, 0, 0)
        self.num_stats_lay.setSpacing(8)
        layout.addWidget(self.num_stats_row)

        # Biểu đồ
        self.figure = Figure(figsize=(6, 4), dpi=100, facecolor=PANEL_BG)
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setStyleSheet(f"background: {PANEL_BG}; border: 1px solid {BORDER}; border-radius: 8px;")
        layout.addWidget(self.canvas, stretch=1)

        # Kết quả phân tích
        self.num_results = _ResultsPanel()
        self.num_results.setFixedHeight(120)
        layout.addWidget(self.num_results)
        return tab

    def _load_sample_numbers(self):
        self.num_input.setText("10, 12, 15, 14, 20, 22, 25, 24, 30, 28, 35, 33")

    def _run_number_analysis(self):
        raw = self.num_input.toPlainText().strip()
        if not raw:
            QMessageBox.warning(self, "Chưa có dữ liệu", "Vui lòng nhập số liệu để phân tích.")
            return

        numbers = []
        for token in raw.replace(",", "\n").split():
            token = token.strip()
            if not token:
                continue
            try:
                numbers.append(float(token))
            except ValueError:
                continue

        if not numbers:
            QMessageBox.warning(self, "Dữ liệu không hợp lệ", "Không tìm thấy số nào hợp lệ.")
            return

        try:
            result = self.analysis.analyze_numbers(numbers)
            self._render_number_result(result)
            self._render_number_chart(result)
        except Exception as e:  # noqa: BLE001
            QMessageBox.critical(self, "Lỗi", f"Lỗi phân tích: {e}")

    def _render_number_result(self, result):
        while self.num_stats_lay.count():
            item = self.num_stats_lay.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        stats = result.get("stats", {})
        trend = result.get("trend", {})
        anomaly = result.get("anomaly", {})

        trend_emoji = {"up": "📈", "down": "📉", "stable": "➡️"}.get(trend.get("direction"), "➡️")
        trend_color = {"up": ACCENT, "down": "#ff6b6b", "stable": "#fdcb6e"}.get(trend.get("direction"), MUTED)

        cards = [
            ("📊", f"{stats.get('avg', 0):g}", "Trung bình"),
            ("📈", f"{stats.get('min', 0):g}", "Min"),
            ("📉", f"{stats.get('max', 0):g}", "Max"),
            ("⚖️", f"{stats.get('median', 0):g}", "Median"),
            ("🔄", f"{stats.get('sum', 0):g}", "Tổng"),
            (trend_emoji, f"{trend.get('direction','stable')} {trend.get('change',0):g}%", "Xu hướng"),
        ]
        for icon, val, label in cards:
            card = _MetricCard(icon, label, trend_color if "Xu hướng" in label else ACCENT)
            card.value.setText(val)
            self.num_stats_lay.addWidget(card)
        self.num_stats_lay.addStretch()

        # Kết quả chi tiết
        anomalies = result.get("anomaly", {}).get("anomalies", [])
        forecast = result.get("forecast", [])
        ano_html = ""
        if anomalies:
            ano_html = "<br>".join(
                f"&nbsp;• Điểm <b style='color:#ff6b6b'>[{a.get('index')}]</b> = {a.get('value'):g} (lệch {a.get('deviation', 0):.1f}σ)"
                for a in anomalies[:6]
            )
        else:
            ano_html = "&nbsp;• Không phát hiện bất thường ✅"

        fc_html = ", ".join(f"{v:g}" for v in forecast) if forecast else "N/A"

        html = f"""
        <div style='color:{TEXT}; font-size:12px;'>
            <b style='color:{ACCENT};'>📐 Thống kê:</b> {stats.get('count',0)} điểm | σ={stats.get('stdev',0):.2f}
            &nbsp;&nbsp; <b style='color:{trend_color};'>{trend_emoji} Xu hướng: {trend.get('direction','stable')} ({trend.get('change',0):g}%)</b><br>
            <b style='color:{ACCENT};'>📈 Dự báo ({len(forecast)} bước):</b> {fc_html}<br>
            <b style='color:{ACCENT};'>🚨 Bất thường ({result.get('anomaly',{}).get('count',0)}):</b><br>{ano_html}
        </div>
        """
        self.num_results.set_html(html)

    def _render_number_chart(self, result):
        self.figure.clear()
        data = result.get("data", [])
        labels = result.get("labels")
        if labels and len(labels) == len(data):
            x = labels
        else:
            x = list(range(1, len(data) + 1))

        ax = self.figure.add_subplot(111)
        ax.set_facecolor(PANEL_BG)
        ax.plot(list(range(len(data))), data, color=ACCENT, linewidth=2, marker="o", markersize=5, label="Dữ liệu")

        # Dự báo
        forecast = result.get("forecast", [])
        if forecast:
            fc_x = list(range(len(data) - 1, len(data) + len(forecast)))
            fc_data = [data[-1]] + forecast
            ax.plot(fc_x, fc_data, color="#fdcb6e", linewidth=2, linestyle="--", marker="o", markersize=5, label="Dự báo")

        # Anomaly
        anomalies = result.get("anomaly", {}).get("anomalies", [])
        for a in anomalies:
            idx = a.get("index", 0)
            if idx < len(data):
                ax.scatter(idx, data[idx], color="#ff6b6b", s=80, zorder=5, edgecolors="white")

        mean = result.get("stats", {}).get("avg")
        if mean is not None:
            ax.axhline(mean, color="#8892b0", linestyle=":", linewidth=1, alpha=0.8, label=f"TB={mean:.1f}")

        ax.set_title("Phân tích số liệu", color=TEXT, fontsize=12)
        ax.tick_params(colors=MUTED)
        ax.xaxis.label.set_color(MUTED)
        ax.yaxis.label.set_color(MUTED)
        for spine in ax.spines.values():
            spine.set_color(BORDER)
        ax.grid(True, color=BORDER, alpha=0.3)
        try:
            if len(data) <= 15:
                ax.set_xticklabels([str(v) for v in range(1, len(data) + 1)], rotation=0, fontsize=8)
        except Exception:  # noqa: BLE001
            pass
        ax.legend(facecolor=PANEL_BG, edgecolor=BORDER, labelcolor=TEXT, fontsize=8)
        self.figure.tight_layout()
        self.canvas.draw()

    # ==================================================================
    # TAB 3: SỨC KHỎE AI & HỆ THỐNG
    # ==================================================================
    def _build_health_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        # Trạng thái AI engine
        ai_box = QFrame()
        ai_box.setStyleSheet(f"QFrame {{ background: {PANEL_BG}; border: 1px solid {BORDER}; border-radius: 8px; }}")
        ai_lay = QVBoxLayout(ai_box)
        ai_lay.setContentsMargins(12, 12, 12, 12)
        self.ai_status = QLabel("")
        self.ai_status.setWordWrap(True)
        self.ai_status.setTextFormat(Qt.RichText)
        self.ai_status.setStyleSheet("background: transparent;")
        ai_lay.addWidget(self.ai_status)
        layout.addWidget(ai_box)

        # Insight hệ thống
        sys_box = QFrame()
        sys_box.setStyleSheet(f"QFrame {{ background: {PANEL_BG}; border: 1px solid {BORDER}; border-radius: 8px; }}")
        sys_lay = QVBoxLayout(sys_box)
        sys_lay.setContentsMargins(12, 12, 12, 12)
        sys_label = QLabel("🩺 Giải pháp thông minh cho hệ thống")
        sys_label.setStyleSheet(f"color: {ACCENT}; font-size: 14px; font-weight: bold; background: transparent;")
        sys_lay.addWidget(sys_label)
        self.sys_insights = QLabel("")
        self.sys_insights.setWordWrap(True)
        self.sys_insights.setTextFormat(Qt.RichText)
        self.sys_insights.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.sys_insights.setStyleSheet("background: transparent;")
        sys_lay.addWidget(self.sys_insights)
        layout.addWidget(sys_box)

        # Nút làm mới
        refresh_btn = _make_button("🔄 Làm mới")
        refresh_btn.clicked.connect(self._refresh_health)
        layout.addWidget(refresh_btn, alignment=Qt.AlignRight)
        layout.addStretch()
        return tab

    def _refresh_health(self):
        status = self.analysis.get_status()
        if status.get("ai_available"):
            ai_html = (
                f"<div style='color:{TEXT}; font-size:13px;'>"
                f"🧠 <b style='color:{ACCENT};'>AI Engine đang hoạt động</b><br>"
                f"&nbsp;• Modules: {', '.join(status.get('modules', [])).replace('_', ' ').title()}<br>"
                f"&nbsp;• Chế độ: <span style='color:{ACCENT};'>Đầy đủ AI</span><br>"
                f"&nbsp;• Trạng thái: ✅ Kích hoạt</div>"
            )
        else:
            ai_html = (
                f"<div style='color:{TEXT}; font-size:13px;'>"
                f"⚠️ <b style='color:#fdcb6e;'>Không tìm thấy module AI SDAIS</b><br>"
                f"&nbsp;• Đang dùng thuật toán cơ bản (fallback)<br>"
                f"&nbsp;• Hệ thống vẫn hoạt động bình thường, không bị gián đoạn<br>"
                f"&nbsp;• Lỗi: <span style='color:#8892b0;'>{status.get('error')}</span></div>"
            )
        self.ai_status.setText(ai_html)

        # Thử lấy stats từ registry (nếu có để hiển thị insight)
        try:
            from .system_registry import get_registry
            registry = get_registry()
            stats = registry.refresh()
            health = self.analysis.analyze_system_health(stats)
            insights = health.get("insights", [])
            score = health.get("health_score", 0)
            score_color = "#64ffda" if score >= 70 else ("#fdcb6e" if score >= 40 else "#ff6b6b")
            insight_html = (
                f"<div style='color:{TEXT}; font-size:13px;'>"
                f"🏆 <b>Sức khỏe hệ thống:</b> <span style='color:{score_color}; font-size:18px;'>{score}%</span><br>"
                + "".join(f"&nbsp;• {ins}<br>" for ins in insights)
                + "</div>"
            )
        except Exception as e:  # noqa: BLE001
            insight_html = (
                f"<div style='color:{TEXT}; font-size:13px;'>"
                f"ℹ️ Không thể phân tích hệ thống lúc này.<br>"
                f"<span style='color:{MUTED};'>Chi tiết: {e}</span></div>"
            )
        self.sys_insights.setText(insight_html)
