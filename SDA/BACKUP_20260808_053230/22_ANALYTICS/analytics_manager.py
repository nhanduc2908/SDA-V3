\"\"\"
ANALYTICS MANAGER - Quan ly Analytics chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class AnalyticsManager(metaclass=Singleton):
    \"\"\"Quản lý Analytics tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._metrics = {}
        self._kpis = {}
        self._dashboards = {}
        self._reports = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Analytics Manager\"\"\"
        try:
            from .metrics_calculator import MetricsCalculator
            from .kpi_tracker import KPITracker
            from .dashboard_builder import DashboardBuilder
            from .report_generator import ReportGenerator
            
            self.metrics_calculator = MetricsCalculator()
            self.kpi_tracker = KPITracker()
            self.dashboard_builder = DashboardBuilder()
            self.report_generator = ReportGenerator()
            
            self.metrics_calculator.initialize()
            self.kpi_tracker.initialize()
            self.dashboard_builder.initialize()
            self.report_generator.initialize()
            
            self._load_default_kpis()
            self._load_default_dashboards()
            self._initialized = True
            self.logger.info("Analytics Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Analytics Manager: {e}")
            return False
    
    def _load_default_kpis(self):
        \"\"\"Tải KPIs mặc định\"\"\"
        from .models.kpi import KPI
        
        default_kpis = [
            KPI(
                name="Revenue Growth",
                description="Tăng trưởng doanh thu",
                category="financial",
                current_value=25.5,
                target_value=30.0,
                unit="%",
                status="on_track",
                trend="up"
            ),
            KPI(
                name="Customer Satisfaction",
                description="Điểm hài lòng khách hàng",
                category="customer",
                current_value=85.0,
                target_value=90.0,
                unit="%",
                status="on_track",
                trend="stable"
            ),
            KPI(
                name="User Engagement",
                description="Tỷ lệ tương tác người dùng",
                category="growth",
                current_value=65.0,
                target_value=75.0,
                unit="%",
                status="warning",
                trend="down"
            )
        ]
        
        for kpi in default_kpis:
            self._kpis[kpi.name] = kpi
    
    def _load_default_dashboards(self):
        \"\"\"Tải dashboards mặc định\"\"\"
        self._dashboards = {
            'executive': {
                'name': 'Executive Dashboard',
                'category': 'executive',
                'description': 'Tổng quan điều hành',
                'widgets': ['revenue', 'users', 'engagement', 'kpi_summary']
            },
            'sales': {
                'name': 'Sales Dashboard',
                'category': 'sales',
                'description': 'Dashboard bán hàng',
                'widgets': ['sales_revenue', 'deals', 'conversion', 'pipeline']
            }
        }
    
    def get_kpis(self) -> Dict[str, Any]:
        \"\"\"Lấy danh sách KPIs\"\"\"
        return {k: v.dict() for k, v in self._kpis.items()}
    
    def get_dashboards(self) -> Dict:
        \"\"\"Lấy danh sách dashboards\"\"\"
        return self._dashboards
    
    def get_kpi_status(self) -> Dict[str, str]:
        \"\"\"Lấy trạng thái KPI\"\"\"
        return {name: kpi.status for name, kpi in self._kpis.items()}
    
    def update_kpi(self, name: str, value: float) -> bool:
        \"\"\"Cập nhật KPI\"\"\"
        if name not in self._kpis:
            return False
        
        kpi = self._kpis[name]
        kpi.previous_value = kpi.current_value
        kpi.current_value = value
        kpi.updated_at = datetime.now()
        
        # Cập nhật trend
        if kpi.current_value > kpi.previous_value:
            kpi.trend = "up"
        elif kpi.current_value < kpi.previous_value:
            kpi.trend = "down"
        else:
            kpi.trend = "stable"
        
        # Cập nhật change
        if kpi.previous_value != 0:
            kpi.change_percent = ((kpi.current_value - kpi.previous_value) / kpi.previous_value) * 100
        
        # Cập nhật status
        if kpi.current_value >= kpi.target_value:
            kpi.status = "exceeded"
        elif kpi.current_value >= kpi.target_value * 0.8:
            kpi.status = "on_track"
        elif kpi.current_value >= kpi.target_value * 0.6:
            kpi.status = "warning"
        else:
            kpi.status = "critical"
        
        self.logger.info(f"KPI updated: {name} = {value}")
        return True
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_kpis': len(self._kpis),
            'kpi_status': self.get_kpi_status(),
            'total_dashboards': len(self._dashboards),
            'total_reports': len(self._reports)
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'analytics_manager': self._initialized,
            'metrics_calculator': hasattr(self, 'metrics_calculator'),
            'kpi_tracker': hasattr(self, 'kpi_tracker'),
            'dashboard_builder': hasattr(self, 'dashboard_builder'),
            'report_generator': hasattr(self, 'report_generator')
        }
