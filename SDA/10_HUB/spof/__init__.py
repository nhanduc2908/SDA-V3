"""
SPOF - Single Point of Orchestration & Failure control

Đây là lớp phối hợp tập trung của SDA. Mọi quyết định quan trọng không do
subsystem tự quyết; subsystem gửi sự kiện qua HUB/SPOF, SPOF điều phối quyết
định dựa trên policy (vd ARI thấy risk HIGH -> gửi ACCOUNT.RISK_HIGH -> SPOF
-> Policy -> ALM lock/suspend).

Bao gồm:
- request_context: ngữ cảnh yêu cầu
- policy: chính sách đánh giá
- decision: quyết định sau đánh giá
- orchestration: điều phối luồng
- workflow: quản lý quy trình
- verification: xác minh trước/sau
- rollback: khôi phục khi lỗi
"""

__all__ = [
    "RequestContext",
    "PolicyEngine",
    "PolicyRule",
    "DecisionEngine",
    "Decision",
    "Orchestrator",
    "WorkflowManager",
    "WorkflowStep",
    "VerificationService",
    "RollbackManager",
]

from .request_context import RequestContext
from .policy import PolicyEngine, PolicyRule
from .decision import DecisionEngine, Decision
from .orchestrator import Orchestrator
from .workflow import WorkflowManager, WorkflowStep
from .verification import VerificationService
from .rollback import RollbackManager
