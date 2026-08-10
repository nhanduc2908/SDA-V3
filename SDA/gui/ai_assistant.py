# ============================================================
# ai_assistant.py - TRỢ LÝ AI THÔNG MINH CHO NGƯỜI DÙNG
# Chatbot hỗ trợ theo vai trò, hướng dẫn sử dụng hệ thống
# ============================================================
"""
AI Assistant - Trợ lý thông minh nhúng trong GUI SDA.

- Trả lời câu hỏi về vai trò, quyền hạn, hệ thống 43
- Gợi ý hướng dẫn theo vai trò người dùng
- Trả lời nhanh về trạng thái hệ thống
- Không cần mạng/AI external — dùng knowledge base nội bộ
"""

from __future__ import annotations

from typing import Dict, Any, List

# ===== Knowledge base vai trò =====
ROLE_GUIDE = {
    "super_admin": {
        "name": "Super Admin",
        "icon": "👑",
        "powers": "Toàn quyền hệ thống: quản lý tất cả 43 hệ thống, người dùng, báo cáo, cài đặt.",
        "tips": [
            "Bạn có quyền truy cập mọi tính năng. Hãy dùng AI Phân tích để giám sát toàn hệ thống.",
            "Khởi động các hệ thống nhỏ qua tab 'Hệ thống 43'.",
            "Theo dõi sức khỏe hệ thống trong tab AI Phân tích > Sức khỏe AI.",
        ],
    },
    "system_admin": {
        "name": "System Admin",
        "icon": "⚙️",
        "powers": "Quản lý hệ thống, người dùng, báo cáo, cài đặt (không phải quyền cao nhất).",
        "tips": [
            "Bạn có thể xem và quản lý người dùng trong tab 'Người dùng'.",
            "Dùng AI Phân tích số liệu để theo dõi hiệu năng.",
        ],
    },
    "security_admin": {
        "name": "Security Admin",
        "icon": "🔒",
        "powers": "Quản lý bảo mật, người dùng, báo cáo bảo mật.",
        "tips": [
            "Kiểm tra báo cáo bảo mật thường xuyên.",
            "Theo dõi cảnh báo bất thường hệ thống trong AI Phân tích.",
        ],
    },
    "dba": {
        "name": "DBA",
        "icon": "🗄️",
        "powers": "Quản lý cơ sở dữ liệu, báo cáo, cài đặt.",
        "tips": [
            "Theo dõi hiệu năng database qua hệ thống DATABASE.",
            "Dùng AI Phân tích số liệu để dự báo dung lượng.",
        ],
    },
    "operations_manager": {
        "name": "Ops Manager",
        "icon": "📊",
        "powers": "Quản lý vận hành, xem báo cáo, hệ thống.",
        "tips": [
            "Giám sát vận hành 43 hệ thống qua tab 'Hệ thống 43'.",
            "Dùng AI Phân tích để nhận insight thông minh về hiệu suất.",
        ],
    },
    "team_leader": {
        "name": "Team Leader",
        "icon": "👥",
        "powers": "Quản lý nhóm, xem báo cáo, hệ thống.",
        "tips": [
            "Xem báo cáo hoạt động của nhóm.",
            "Dùng dashboard hệ thống để theo dõi tiến độ.",
        ],
    },
    "analyst": {
        "name": "Analyst",
        "icon": "📈",
        "powers": "Phân tích dữ liệu, xem báo cáo, hệ thống.",
        "tips": [
            "Dùng tab 'AI Phân tích' để phân tích dữ liệu đầu vào mạnh mẽ.",
            "Phân tích văn bản: dán text để lấy cảm xúc, từ khóa, tóm tắt.",
            "Phân tích số liệu: nhập số để xem trend, dự báo, bất thường.",
        ],
    },
    "operator": {
        "name": "Operator",
        "icon": "🖥️",
        "powers": "Vận hành hệ thống, xem dashboard.",
        "tips": [
            "Dùng tab 'Hệ thống 43' để theo dõi trạng thái.",
            "Xem AI Phân tích để hiểu số liệu vận hành.",
        ],
    },
    "user": {
        "name": "User",
        "icon": "👤",
        "powers": "Truy cập cơ bản: dashboard, hệ thống.",
        "tips": [
            "Khám phá dashboard và hệ thống 43.",
            "Dùng AI Phân tích để phân tích dữ liệu của bạn.",
        ],
    },
    "guest": {
        "name": "Guest",
        "icon": "👋",
        "powers": "Truy cập hạn chế: chỉ xem dashboard, hệ thống.",
        "tips": [
            "Chỉ có thể xem dashboard và hệ thống.",
            "Liên hệ admin để nâng quyền.",
        ],
    },
}

# ===== Knowledge base hệ thống nổi bật =====
FEATURED_SYSTEMS = {
    "SDAIS": "🤖 Hệ thống AI/ML phân tích thông minh — engine cho mọi tính năng AI của GUI.",
    "CORE": "⚙️ Lõi dùng chung, xử lý logic nền tảng cho toàn hệ thống.",
    "HUB": "🔗 Service Hub — trung tâm tích hợp 43 hệ thống.",
    "SOC": "🛡️ Trung tâm giám sát an ninh, phát hiện xâm nhập.",
    "DATABASE": "🗄️ Kết nối và quản lý cơ sở dữ liệu.",
    "ANALYTICS": "📊 Thống kê, dashboard nghiệp vụ.",
}


class AIAssistant:
    """Trợ lý AI với knowledge base nội bộ."""

    def __init__(self, user_data: Dict[str, Any]):
        self.user_data = user_data or {}
        self.role = self.user_data.get("role", "guest")
        self.name = self.user_data.get("fullname", "User")
        self.role_info = ROLE_GUIDE.get(self.role, ROLE_GUIDE["guest"])

    def greeting(self) -> List[Dict[str, str]]:
        """Tin nhắn chào mừng."""
        return [
            {"sender": "ai", "text": (
                f"Xin chào <b>{self.name}</b> ({self.role_info['icon']} {self.role_info['name']})! "
                f"Tôi là <b>Trợ lý AI</b> của SDA. Tôi có thể giúp gì cho bạn hôm nay?"
            )},
            {"sender": "ai", "text": (
                "💡 <b>Gợi ý:</b> " + self.role_info["tips"][0]
            )},
        ]

    def respond(self, message: str) -> List[Dict[str, str]]:
        """Trả lời câu hỏi của người dùng."""
        msg = message.lower().strip()
        replies = []

        if not msg:
            replies.append({"sender": "ai", "text": "Bạn muốn hỏi gì về hệ thống SDA?"})
            return replies

        # Xử lý theo từ khóa
        if any(k in msg for k in ["xin chào", "hello", "hi", "chào"]):
            replies.append({"sender": "ai", "text": f"Chào {self.name}! Tôi luôn sẵn sàng hỗ trợ bạn. 😊"})

        if any(k in msg for k in ["vai trò", "quyền", "role", "permission"]):
            replies.append({"sender": "ai", "text": (
                f"Bạn đang có vai trò <b>{self.role_info['icon']} {self.role_info['name']}</b>.<br>"
                f"🔑 <b>Quyền:</b> {self.role_info['powers']}"
            )})

        if any(k in msg for k in ["hướng dẫn", "cách dùng", "how", "giúp"]):
            tips = "".join(f"&nbsp;• {tip}<br>" for tip in self.role_info["tips"])
            replies.append({"sender": "ai", "text": (
                f"📘 <b>Hướng dẫn cho {self.role_info['name']}:</b><br>{tips}"
            )})

        if any(k in msg for k in ["hệ thống 43", "43 hệ thống", "systems", "hệ thống"]):
            replies.append({"sender": "ai", "text": (
                "🌐 SDA có <b>43 hệ thống nhỏ</b> chia thành <b>10 nhóm</b>: "
                "Lõi, Giao diện, Bảo mật, Dữ liệu, Tài liệu, Quy trình, Giám sát, "
                "Tích hợp, Quản trị, Phụ trợ.<br>"
                "Mở tab <b>'Hệ thống 43'</b> để xem chi tiết từng hệ thống."
            )})

        for code, desc in FEATURED_SYSTEMS.items():
            if code.lower() in msg:
                replies.append({"sender": "ai", "text": f"{desc}"})

        if any(k in msg for k in ["phân tích", "ai phân tích", "dữ liệu"]):
            replies.append({"sender": "ai", "text": (
                "🤖 <b>AI Phân tích Dữ liệu:</b><br>"
                "&nbsp;• <b>Văn bản:</b> dán text → cảm xúc, thực thể, từ khóa, tóm tắt.<br>"
                "&nbsp;• <b>Số liệu:</b> nhập số → thống kê, xu hướng, dự báo, bất thường + biểu đồ.<br>"
                "Chuyển đến tab <b>'AI Phân tích'</b> để bắt đầu!"
            )})

        if any(k in msg for k in ["cảm ơn", "thanks", "thank"]):
            replies.append({"sender": "ai", "text": "Rất vui được giúp bạn! Cần gì thêm cứ hỏi nhé. 👍"})

        if any(k in msg for k in ["ai", "bạn là", "trợ lý"]):
            replies.append({"sender": "ai", "text": (
                "Tôi là <b>Trợ lý AI SDA</b> — được xây dựng để hỗ trợ người dùng "
                "khai thác hệ thống 43 một cách tốt nhất. Tôi hoạt động hoàn toàn "
                "trên knowledge base nội bộ, không cần kết nối mạng."
            )})

        if not replies:
            replies.append({"sender": "ai", "text": (
                "Tôi chưa hiểu câu hỏi này. Bạn có thể hỏi về:\n"
                "• Vai trò/quyền của bạn\n"
                "• Hướng dẫn sử dụng\n"
                "• 43 hệ thống\n"
                "• AI Phân tích dữ liệu\n"
                "• Cụ thể một hệ thống (VD: SDAIS, CORE, HUB)"
            )})

        return replies


# Singleton theo user
_instances: Dict[str, AIAssistant] = {}


def get_assistant(user_data: Dict[str, Any]) -> AIAssistant:
    """Lấy assistant theo user (cache theo role)."""
    role = user_data.get("role", "guest")
    if role not in _instances:
        _instances[role] = AIAssistant(user_data)
    return _instances[role]
