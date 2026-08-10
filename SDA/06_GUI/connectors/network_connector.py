import socket
import subprocess
import platform
import re

class NetworkConnector:
    """Quản lý kết nối mạng"""
    
    def __init__(self, config):
        self.config = config
        self.status_message = "Đang khởi tạo..."
        self.hosts = config.get('hosts', [])
    
    def get_name(self):
        return "Network"
    
    def check_connection(self):
        """Kiểm tra kết nối mạng"""
        try:
            if not self.hosts:
                self.status_message = "Chưa cấu hình hosts"
                return 'unknown'
            
            failed_hosts = []
            for host in self.hosts:
                if not self._ping_host(host.get('host', '')):
                    failed_hosts.append(host.get('name', 'unknown'))
            
            if failed_hosts:
                self.status_message = f"Lỗi: {', '.join(failed_hosts)}"
                return 'error'
            else:
                self.status_message = f"{len(self.hosts)} hosts hoạt động"
                return 'connected'
                
        except Exception as e:
            self.status_message = f"Lỗi: {str(e)}"
            return 'error'
    
    def _ping_host(self, host):
        """Ping một host"""
        if not isinstance(host, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,252}", host):
            return False
        try:
            system = platform.system()
            if system == 'Windows':
                cmd = ['ping', '-n', '1', '-w', '2000', host]
            else:
                cmd = ['ping', '-c', '1', '-W', '2', host]
            
            result = subprocess.run(cmd, shell=False, capture_output=True, text=True,
                                    timeout=3, check=False)
            return result.returncode == 0
        except (OSError, subprocess.SubprocessError):
            return False
    
    def get_status_message(self):
        return self.status_message
    
    def get_details(self):
        host_status = []
        for host in self.hosts:
            status = self._ping_host(host.get('host', ''))
            host_status.append({
                'name': host.get('name', 'unknown'),
                'host': host.get('host', ''),
                'status': '✅' if status else '❌'
            })
        
        return {
            'total_hosts': len(self.hosts),
            'hosts': host_status,
            'message': self.status_message
        }
    
    def reconnect(self):
        return self.check_connection() == 'connected'
