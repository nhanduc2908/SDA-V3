# ============================================================
# 37_BRS - Backup & Recovery System Service
# Sao lưu dữ liệu, tạo snapshot, phục hồi
# ============================================================

from __future__ import annotations

import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional


class BackupJob:
    """Model tiến trình sao lưu."""

    def __init__(self, source: str, target: str, backup_type: str = "full"):
        self.backup_id = str(uuid.uuid4())[:8]
        self.source = source
        self.target = target
        self.backup_type = backup_type  # full / incremental / differential
        self.status = "pending"  # pending / running / completed / failed
        self.size_bytes = 0
        self.started_at = datetime.now().isoformat()
        self.completed_at = None


class RecoveryPoint:
    """Model điểm phục hồi."""

    def __init__(self, backup_id: str, label: str):
        self.point_id = str(uuid.uuid4())[:8]
        self.backup_id = backup_id
        self.label = label
        self.created_at = datetime.now().isoformat()
        self.verified = False


class BackupService:
    """Dịch vụ sao lưu và phục hồi."""

    def __init__(self, config: Dict = None):
        self.config = config or {
            "backup_dir": "backups",
            "retention_days": 30,
            "schedule": "0 2 * * *",  # cron: 2am hàng ngày
        }
        self.jobs: List[BackupJob] = []
        self.recovery_points: List[RecoveryPoint] = []

    def create_backup(self, source: str, target: str = None,
                      backup_type: str = "full") -> BackupJob:
        """Tạo tiến trình sao lưu."""
        target = target or self.config.get("backup_dir")
        job = BackupJob(source, target, backup_type)
        self.jobs.append(job)
        return job

    def start_backup(self, backup_id: str) -> bool:
        """Bắt đầu sao lưu."""
        job = self._find_job(backup_id)
        if not job:
            return False
        job.status = "running"
        job.started_at = datetime.now().isoformat()
        return True

    def complete_backup(self, backup_id: str, size_bytes: int = 0) -> bool:
        """Hoàn tất sao lưu."""
        job = self._find_job(backup_id)
        if not job:
            return False
        job.status = "completed"
        job.size_bytes = size_bytes
        job.completed_at = datetime.now().isoformat()
        # Tạo recovery point
        self.recovery_points.append(RecoveryPoint(backup_id,
                                                  f"Backup {backup_id} completed"))
        return True

    def fail_backup(self, backup_id: str, reason: str = "") -> bool:
        """Đánh dấu sao lưu thất bại."""
        job = self._find_job(backup_id)
        if not job:
            return False
        job.status = "failed"
        job.completed_at = datetime.now().isoformat()
        return True

    def restore(self, point_id: str) -> Dict:
        """Phục hồi từ điểm khôi phục."""
        point = next((p for p in self.recovery_points if p.point_id == point_id), None)
        if not point:
            return {"error": "recovery point not found"}
        return {
            "restored": True,
            "point": point.label,
            "backup_id": point.backup_id,
            "timestamp": datetime.now().isoformat(),
        }

    def verify_recovery_point(self, point_id: str) -> bool:
        """Xác minh điểm khôi phục."""
        point = next((p for p in self.recovery_points if p.point_id == point_id), None)
        if point:
            point.verified = True
            return True
        return False

    def cleanup_expired(self) -> int:
        """Dọn dẹp backup quá hạn, trả về số lượng đã xóa."""
        cutoff = datetime.now() - timedelta(days=self.config.get("retention_days", 30))
        to_delete = []
        for job in self.jobs:
            if job.completed_at:
                try:
                    if datetime.fromisoformat(job.completed_at) < cutoff:
                        to_delete.append(job)
                except ValueError:
                    continue
        for job in to_delete:
            self.jobs.remove(job)
        return len(to_delete)

    def _find_job(self, backup_id: str) -> Optional[BackupJob]:
        return next((j for j in self.jobs if j.backup_id == backup_id), None)

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        completed = len([j for j in self.jobs if j.status == "completed"])
        running = len([j for j in self.jobs if j.status == "running"])
        failed = len([j for j in self.jobs if j.status == "failed"])
        return {
            "total_backups": len(self.jobs),
            "completed": completed,
            "running": running,
            "failed": failed,
            "recovery_points": len(self.recovery_points),
        }
