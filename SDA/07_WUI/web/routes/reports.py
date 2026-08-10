"""Reports routes — API tạo báo cáo + xuất CSV cho Web Application SDA."""

from __future__ import annotations

import csv
import io
import logging
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel

from web.api_client import ApiClient

logger = logging.getLogger("sda.wui.routes.reports")

router = APIRouter()


def get_api_client(request: Request) -> ApiClient:
    """Lấy ApiClient từ app state."""
    return request.app.state.api_client


class GenerateReportRequest(BaseModel):
    """Request tạo báo cáo."""

    type: str = "summary"


@router.post("/generate")
async def generate_report(
    body: GenerateReportRequest,
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Tạo báo cáo."""
    try:
        result = client.generate_report(body.type)
        return JSONResponse(status_code=200, content={"success": True, "data": result})
    except Exception as exc:
        logger.error("Lỗi tạo báo cáo: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể tạo báo cáo"},
        )


@router.get("/export/csv")
async def export_csv(
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Xuất báo cáo CSV danh sách hệ thống."""
    try:
        systems = client.get_systems()

        # Tạo CSV trong bộ nhớ
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Mã", "Hệ thống", "Nhóm", "Mô tả", "Trạng thái", "Uptime (%)", "CPU (%)", "RAM (%)"])
        for s in systems:
            writer.writerow([
                s.get("code", ""),
                s.get("system", ""),
                s.get("group", ""),
                s.get("description", ""),
                s.get("status", ""),
                s.get("uptime", ""),
                s.get("cpu", ""),
                s.get("memory", ""),
            ])

        output.seek(0)
        filename = "sda_systems_report.csv"

        return StreamingResponse(
            iter([output.getvalue()]),
            media_type="text/csv; charset=utf-8",
            headers={"Content-Disposition": f"attachment; filename={filename}"},
        )
    except Exception as exc:
        logger.error("Lỗi xuất CSV: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể xuất CSV"},
        )
