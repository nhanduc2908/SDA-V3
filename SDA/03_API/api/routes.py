"""Routes Registry - Đăng ký TOÀN BỘ API cho các chức năng của hệ thống SDA.

Đảm bảo API Gateway có đủ API để TẢI các chức năng của mọi hệ thống:
- Bảo mật (SOC, SECURITY, UMS, AMS, AUD, LOG)
- Dữ liệu (DBADC, SDAIS, ANALYTICS, SEARCH)
- Tài liệu (DMS, FMS, KMS, RMS, EXIM)
- Quy trình (WFS, TASK, SCHEDULER, QUEUE)
- Giám sát (MON, NOC, ROC, NTS, BRS)
- Quản trị (ADMIN, DEPLOY, TRANSLATION, PAYMENT)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List

from api.constants import API_VERSIONS, RouteMethod
from api.gateway import APIGateway


@dataclass
class ResourceSchema:
    """Định nghĩa tài nguyên API cho một hệ thống con."""

    system: str  # Mã hệ thống (UMS, DMS, ...)
    resource: str  # Tên tài nguyên (users, documents, ...)
    description: str = ""
    methods: tuple = (RouteMethod.GET,)  # Các method hỗ trợ


# =====================================================================
# SCHEMA CÁC TÀI NGUYÊN API CHO MỌI HỆ THỐNG
# =====================================================================
RESOURCE_SCHEMAS: List[ResourceSchema] = [
    # --- BẢO MẬT (6 hệ thống) ---
    ResourceSchema("SOC", "alerts", "Cảnh báo an ninh, sự cố", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("SOC", "incidents", "Sự cố bảo mật", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("SECURITY", "encryption", "Mã hóa dữ liệu", (RouteMethod.POST,)),
    ResourceSchema("SECURITY", "mfa", "Xác thực đa yếu tố", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("UMS", "users", "Quản lý người dùng", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT, RouteMethod.DELETE)),
    ResourceSchema("UMS", "groups", "Quản lý nhóm người dùng", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("AMS", "roles", "Quản lý vai trò", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("AMS", "permissions", "Quản lý quyền", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("AUD", "audit_logs", "Nhật ký kiểm toán", (RouteMethod.GET,)),
    ResourceSchema("LOG", "logs", "Log hệ thống", (RouteMethod.GET, RouteMethod.POST)),

    # --- DỮ LIỆU (4 hệ thống) ---
    ResourceSchema("DBADC", "warehouse", "Kho dữ liệu", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("DBADC", "etl_jobs", "Pipeline ETL", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("SDAIS", "models", "Mô hình AI/ML", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("SDAIS", "predictions", "Dự đoán AI", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("ANALYTICS", "reports", "Báo cáo thống kê", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("ANALYTICS", "trends", "Phân tích xu hướng", (RouteMethod.GET,)),
    ResourceSchema("SEARCH", "search", "Tìm kiếm nâng cao", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("SEARCH", "indices", "Quản lý index", (RouteMethod.GET, RouteMethod.PUT)),

    # --- TÀI LIỆU (5 hệ thống) ---
    ResourceSchema("DMS", "documents", "Quản lý văn bản", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT, RouteMethod.DELETE)),
    ResourceSchema("DMS", "versions", "Phiên bản tài liệu", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("FMS", "files", "Quản lý file", (RouteMethod.GET, RouteMethod.POST, RouteMethod.DELETE)),
    ResourceSchema("FMS", "uploads", "Upload file", (RouteMethod.POST,)),
    ResourceSchema("KMS", "articles", "Bài viết tri thức", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("KMS", "faqs", "Câu hỏi thường gặp", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("RMS", "report_templates", "Mẫu báo cáo", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("RMS", "generated", "Báo cáo đã tạo", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("EXIM", "exports", "Xuất dữ liệu", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("EXIM", "imports", "Nhập dữ liệu", (RouteMethod.POST, RouteMethod.GET)),

    # --- QUY TRÌNH (4 hệ thống) ---
    ResourceSchema("WFS", "workflows", "Quy trình làm việc", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("WFS", "approvals", "Phê duyệt", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("TASK", "tasks", "Quản lý công việc", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT, RouteMethod.DELETE)),
    ResourceSchema("SCHEDULER", "jobs", "Lịch tác vụ", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("QUEUE", "messages", "Message queue", (RouteMethod.POST, RouteMethod.GET)),

    # --- GIÁM SÁT (5 hệ thống) ---
    ResourceSchema("MON", "metrics", "Metric giám sát", (RouteMethod.GET,)),
    ResourceSchema("MON", "alerts", "Cảnh báo giám sát", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("NOC", "network", "Giám sát mạng", (RouteMethod.GET,)),
    ResourceSchema("ROC", "resources", "Tài nguyên tối ưu", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("ROC", "scaling", "Auto-scaling", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("NTS", "notifications", "Thông báo", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("NTS", "templates", "Mẫu thông báo", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("BRS", "backups", "Sao lưu", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("BRS", "restores", "Phục hồi", (RouteMethod.POST, RouteMethod.GET)),

    # --- QUẢN TRỊ (4 hệ thống) ---
    ResourceSchema("ADMIN", "settings", "Cấu hình admin", (RouteMethod.GET, RouteMethod.PUT)),
    ResourceSchema("ADMIN", "master_data", "Danh mục", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("DEPLOY", "deployments", "Triển khai", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("DEPLOY", "pipelines", "Pipeline CI/CD", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("TRANSLATION", "translations", "Bản dịch i18n", (RouteMethod.GET, RouteMethod.POST, RouteMethod.PUT)),
    ResourceSchema("TRANSLATION", "locales", "Ngôn ngữ", (RouteMethod.GET, RouteMethod.POST)),
    ResourceSchema("PAYMENT", "transactions", "Giao dịch thanh toán", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("PAYMENT", "invoices", "Hóa đơn", (RouteMethod.GET, RouteMethod.POST)),

    # --- PHỤ TRỢ ---
    ResourceSchema("TESTS", "tests", "Kiểm thử", (RouteMethod.POST, RouteMethod.GET)),
    ResourceSchema("DOCS", "docs", "Tài liệu kỹ thuật", (RouteMethod.GET, RouteMethod.POST)),
]


class RouteRegistry:
    """Đăng ký TOÀN BỘ API cho mọi chức năng hệ thống SDA vào gateway."""

    def __init__(self, gateway: APIGateway) -> None:
        self._gateway = gateway
        self._registered: List[Dict[str, Any]] = []

    def register_all(self, versions: List[str] = API_VERSIONS) -> int:
        """Đăng ký tất cả resource scheme cho các phiên bản.

        Trả về tổng số route đã đăng ký.
        """
        count = 0
        for schema in RESOURCE_SCHEMAS:
            for version in versions:
                for method in schema.methods:
                    # Route CRUD chuẩn cho resource
                    self._gateway.register_route(
                        path=schema.resource,
                        target_service=schema.system,
                        version=version,
                        method=method,
                    )
                    count += 1
                    # Route chi tiết theo id (cho GET/PUT/DELETE)
                    if method in (
                        RouteMethod.GET,
                        RouteMethod.PUT,
                        RouteMethod.DELETE,
                    ):
                        self._gateway.register_route(
                            path=f"{schema.resource}/{{record_id}}",
                            target_service=schema.system,
                            version=version,
                            method=method,
                        )
                        count += 1

            self._registered.append(
                {
                    "system": schema.system,
                    "resource": schema.resource,
                    "description": schema.description,
                }
            )
        return count

    def register_for_version(self, version: str) -> int:
        """Đăng ký tất cả API chỉ cho một phiên bản."""
        return self.register_all(versions=[version])

    def list_resources(self) -> List[Dict[str, Any]]:
        """Danh sách resource đã đăng ký."""
        return self._registered

    def resources_by_system(self) -> Dict[str, List[str]]:
        """Nhóm resource theo hệ thống."""
        result: Dict[str, List[str]] = {}
        for schema in RESOURCE_SCHEMAS:
            result.setdefault(schema.system, []).append(schema.resource)
        return result


def register_all_api(gateway: APIGateway, versions: List[str] = API_VERSIONS) -> int:
    """Đăng ký toàn bộ API cho mọi chức năng vào gateway."""
    registry = RouteRegistry(gateway)
    return registry.register_all(versions=versions)
