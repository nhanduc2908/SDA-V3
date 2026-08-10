import socket
import subprocess
import platform
import re

class ServiceConnector:
    """Quản lý kết nối các dịch vụ"""
    
    def __init__(self, services):
        self.services = services
        self.status_message = "Đang khởi tạo..."
    
    def get_name(self):
        return "Services"
    
    def check_connection(self):
        """Kiểm tra các dịch vụ"""
        try:
            if not self.services:
                self.status_message = "Chưa cấu hình dịch vụ"
                return 'unknown'
            
            failed_services = []
            for service in self.services:
                if not self._check_service(service):
                    failed_services.append(service.get('name', 'unknown'))
            
            if failed_services:
                self.status_message = f"Lỗi: {', '.join(failed_services)}"
                return 'error'
            else:
                self.status_message = f"{len(self.services)} dịch vụ hoạt động"
                return 'connected'
                
        except Exception as e:
            self.status_message = f"Lỗi: {str(e)}"
            return 'error'
    
    def _check_service(self, service):
        """Kiểm tra một dịch vụ cụ thể"""
        service_type = service.get('type', 'port')
        
        if service_type == 'port':
            host = service.get('host', 'localhost')
            port = service.get('port', 80)
            return self._check_port(host, port)
        elif service_type == 'process':
            process_name = service.get('name', '')
            return self._check_process(process_name)
        
        return False
    
    def _check_port(self, host, port):
        """Kiểm tra kết nối cổng"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((host, port))
            sock.close()
            return result == 0
        except:
            return False
    
    def _check_process(self, process_name):
        """Kiểm tra process đang chạy"""
        if not isinstance(process_name, str) or not re.fullmatch(r"[A-Za-z0-9_.+-]{1,128}", process_name):
            return False
        try:
            system = platform.system()
            if system == 'Windows':
                cmd = ['tasklist', '/FI', f'IMAGENAME eq {process_name}']
                result = subprocess.run(cmd, shell=False, capture_output=True,
                                        text=True, timeout=3, check=False)
                return process_name.casefold() in result.stdout.casefold()
            else:
                result = subprocess.run(['pgrep', '-x', process_name], shell=False,
                                        capture_output=True, text=True, timeout=3,
                                        check=False)
                return result.returncode == 0
        except (OSError, subprocess.SubprocessError):
            return False
    
    def get_status_message(self):
        return self.status_message
    
    def get_details(self):
        service_status = []
        for service in self.services:
            status = self._check_service(service)
            service_status.append({
                'name': service.get('name', 'unknown'),
                'status': '✅' if status else '❌',
                'details': f"{service.get('host', 'localhost')}:{service.get('port', '')}"
            })
        
        return {
            'total_services': len(self.services),
            'services': service_status,
            'message': self.status_message
        }
    
    def reconnect(self):
        return self.check_connection() == 'connected'
