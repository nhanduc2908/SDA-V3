\"\"\"
SECURITY DASHBOARD - Dashboard bao mat
\"\"\"

from typing import Dict, Any


class SecurityDashboard:
    \"\"\"Dashboard bảo mật\"\"\"
    
    def __init__(self, soc_manager):
        self.soc_manager = soc_manager
    
    def get_data(self) -> Dict[str, Any]:
        \"\"\"Lấy dữ liệu dashboard\"\"\"
        stats = self.soc_manager.get_statistics()
        status = self.soc_manager.get_status()
        
        return {
            'status': status,
            'statistics': stats,
            'alerts': self.soc_manager.get_alerts()[:10],
            'incidents': self.soc_manager.get_incidents()[:10],
            'timestamp': datetime.now().isoformat()
        }
    
    def get_widgets(self) -> Dict[str, Any]:
        \"\"\"Lấy dữ liệu widgets\"\"\"
        return {
            'total_threats': len(self.soc_manager._threats),
            'active_alerts': len(self.soc_manager.get_alerts('active')),
            'critical_incidents': len(self.soc_manager.get_incidents('critical')),
            'system_health': 'good'
        }
