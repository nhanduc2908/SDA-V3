# ============================================================
# system_detail.py - CHI TIẾT RÕ RÀNG CHO TỪNG HỆ THỐNG (43)
# Cung cấp dialog chi tiết đầy đủ + AI recommendations
# ============================================================
"""
System Detail - Dialog chi tiết cho từng hệ thống trong 43.

Nâng cao khả năng 'hiểu' từng hệ thống nhỏ:
- Thông tin đầy đủ (mã, nhóm, cổng, đường dẫn, mô tả)
- Trạng thái rõ ràng (icon + màu)
- Kết nối hiện tại
- Khuyến nghị AI thông minh
- Nhận diện nhóm lân cận
"""

from __future__ import annotations

from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from .ai_analysis import get_ai_analysis

PANEL_BG = "#112240"
BORDER = "#233554"
TEXT = "#ccd6f6"
MUTED = "#8892b0"
ACCENT = "#64ffda"

STATUS_INFO = {
    "present": ("Sẵn sàng", "✅", "#64ffda"),
    "empty": ("Thư mục trống", "⚠️", "#fdcb6e"),
    "missing": ("Thiếu thư mục", "❌", "#ff6b6b"),
}


def _open_related(parent, system, registry):
    """Mở chi tiết hệ thống liên quan cùng nhóm."""
    show_system_detail(parent, system, registry)


def show_system_detail(parent, system: dict, registry=None):
    """Hiển thị dialog chi tiết hệ thống (mãi cho từng hệ thống 43)."""
    dlg = QDialog(parent)
    dlg.setWindowTitle(f"Hệ thống {system.get('code', '')}")
    dlg.setMinimumWidth(520)
    dlg.setStyleSheet(f"QDialog {{ background: #0a192f; }}")

    analysis = get_ai_analysis()
    try:
        detail = analysis.analyze_single_system(system)
    except Exception:
        detail = {
            "code": system.get("code"),
            "name": system.get("name"),
            "status_text": STATUS_INFO.get(system.get("status"), ("Không rõ", "❓", "#8892b0"))[0],
            "status_icon": STATUS_INFO.get(system.get("status"), ("Không rõ", "❓", "#8892b0"))[1],
            "status_color": "#8892b0",
            "connection": "Offline",
            "port": system.get("port") or "N/A",
            "group": system.get("group"),
            "path": system.get("path"),
            "desc": system.get("desc"),
            "recommendations": ["Không thể phân tích chi tiết lúc này."],
        }

    layout = QVBoxLayout(dlg)
    layout.setContentsMargins(20, 20, 20, 20)
    layout.setSpacing(10)

    # ===== Header =====
    header = QHBoxLayout()
    icon = QLabel(system.get("icon", "📦"))
    icon.setStyleSheet("font-size: 40px; background: transparent;")
    header.addWidget(icon)
    col = QVBoxLayout()
    code = QLabel(system.get("code", ""))
    code.setStyleSheet("color: %s; font-size: 20px; font-weight: bold; background: transparent;" % detail["status_color"])
    col.addWidget(code)
    name = QLabel(system.get("name", ""))
    name.setStyleSheet("color: %s; font-size: 15px; background: transparent;" % TEXT)
    col.addWidget(name)
    header.addLayout(col)
    header.addStretch()
    status_badge = QLabel("%s %s" % (detail["status_icon"], detail["status_text"]))
    status_badge.setStyleSheet("""
        QLabel {
            color: %s;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
            padding: 5px 12px;
            font-weight: bold;
        }
    """ % detail["status_color"])
    header.addWidget(status_badge)
    layout.addLayout(header)

    # ===== Thông tin =====
    info_frame = QFrame()
    info_frame.setStyleSheet("QFrame { background: %s; border: 1px solid %s; border-radius: 8px; }" % (PANEL_BG, BORDER))
    info_lay = QGridLayout(info_frame)
    info_lay.setContentsMargins(15, 12, 15, 12)
    info_lay.setHorizontalSpacing(15)
    info_lay.setVerticalSpacing(8)

    rows_info = [
        ("🔌 Kết nối:", detail["connection"]),
        ("🌐 Cổng:", str(detail["port"])),
        ("📁 Nhóm:", str(detail["group"]).title()),
        ("📂 Đường dẫn:", str(detail["path"])),
    ]
    for r, (k, v) in enumerate(rows_info):
        kl = QLabel(k)
        kl.setStyleSheet("color: %s; font-weight: bold; font-size: 13px; background: transparent;" % MUTED)
        info_lay.addWidget(kl, r, 0)
        vl = QLabel(v)
        vl.setStyleSheet("color: %s; font-size: 13px; background: transparent;" % TEXT)
        vl.setWordWrap(True)
        info_lay.addWidget(vl, r, 1)

    layout.addWidget(info_frame)

    # ===== Mô tả =====
    desc = QLabel("💡 %s" % system.get("desc", ""))
    desc.setWordWrap(True)
    desc.setStyleSheet("color: %s; font-size: 13px; padding: 4px; background: transparent;" % MUTED)
    layout.addWidget(desc)

    # ===== Khuyến nghị AI =====
    rec_box = QFrame()
    rec_box.setStyleSheet("QFrame { background: rgba(100,255,218,0.05); border: 1px solid %s; border-radius: 8px; }" % ACCENT)
    rec_lay = QVBoxLayout(rec_box)
    rec_lay.setContentsMargins(12, 10, 12, 10)
    rec_t = QLabel("🧠 Khuyến nghị AI")
    rec_t.setStyleSheet("color: %s; font-size: 13px; font-weight: bold; background: transparent;" % ACCENT)
    rec_lay.addWidget(rec_t)
    for rec in detail.get("recommendations", []):
        rec_item = QLabel("&nbsp;• %s" % rec)
        rec_item.setWordWrap(True)
        rec_item.setTextFormat(Qt.RichText)
        rec_item.setStyleSheet("color: %s; font-size: 12px; background: transparent;" % TEXT)
        rec_lay.addWidget(rec_item)
    layout.addWidget(rec_box)

    # ===== Hệ thống cùng nhóm =====
    if registry is not None:
        try:
            same_group = [s for s in registry.get_all() if s["group"] == system.get("group")]
            if same_group:
                grp_t = QLabel("📁 Cùng nhóm %s:" % str(system.get("group")).title())
                grp_t.setStyleSheet("color: %s; font-size: 12px; background: transparent;" % MUTED)
                layout.addWidget(grp_t)
                chips = QWidget()
                chips_lay = QHBoxLayout(chips)
                chips_lay.setContentsMargins(0, 0, 0, 0)
                chips_lay.setSpacing(6)
                for sg in same_group:
                    if sg["code"] == system.get("code"):
                        continue
                    scode = sg["code"]
                    scolor = STATUS_INFO.get(sg.get("status"), ("", "❓", "#8892b0"))[2]
                    chip = QPushButton("%s %s" % (sg.get("icon"), scode))
                    chip.setStyleSheet("""
                        QPushButton {
                            background: %s;
                            color: %s;
                            border: 1px solid %s;
                            border-radius: 12px;
                            padding: 4px 10px;
                            font-size: 11px;
                        }
                        QPushButton:hover { background: #1a2f5a; }
                    """ % (PANEL_BG, scolor, BORDER))
                    chip.clicked.connect(lambda _, c=sg: _open_related(dlg.parent(), c, registry))
                    chips_lay.addWidget(chip)
                chips_lay.addStretch()
                layout.addWidget(chips)
        except Exception:
            pass

    # ===== Footer buttons =====
    footer = QHBoxLayout()
    footer.addStretch()
    close_btn = QPushButton("🔙 Đóng")
    close_btn.setStyleSheet("""
        QPushButton {
            background: #1a2f5a;
            color: %s;
            border: 1px solid %s;
            border-radius: 6px;
            padding: 8px 18px;
            font-weight: bold;
        }
        QPushButton:hover { background: #233554; }
    """ % (ACCENT, BORDER))
    close_btn.clicked.connect(dlg.accept)
    footer.addWidget(close_btn)
    layout.addLayout(footer)

    dlg.exec_()
