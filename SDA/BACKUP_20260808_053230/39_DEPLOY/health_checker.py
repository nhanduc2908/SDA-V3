\"\"\"
HEALTH CHECKER - Kiem tra suc khoe
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import requests
import subprocess
import time
from datetime import datetime


class HealthChecker:
    \"\"\"Kiểm tra sức khỏe\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._health_checks = {}
        self._results = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("HealthChecker initialized")
        return True
    
    def check_health(self, target: Dict) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        target_type = target.get('type', 'http')
        
        if target_type == 'http':
            return self._check_http(target)
        elif target_type == 'command':
            return self._check_command(target)
        elif target_type == 'tcp':
            return self._check_tcp(target)
        else:
            return {'status': 'unknown', 'error': f'Unsupported type: {target_type}'}
    
    def _check_http(self, target: Dict) -> Dict:
        \"\"\"Kiểm tra HTTP\"\"\"
        url = target.get('url')
        timeout = target.get('timeout', 5)
        
        try:
            start_time = time.time()
            response = requests.get(url, timeout=timeout)
            response_time = time.time() - start_time
            
            return {
                'status': 'healthy' if response.status_code < 400 else 'unhealthy',
                'response_time': response_time,
                'status_code': response.status_code,
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'status': 'unhealthy',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def _check_command(self, target: Dict) -> Dict:
        \"\"\"Kiểm tra command\"\"\"
        command = target.get('command')
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            return {
                'status': 'healthy' if result.returncode == 0 else 'unhealthy',
                'return_code': result.returncode,
                'output': result.stdout,
                'error': result.stderr,
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'status': 'unhealthy',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def _check_tcp(self, target: Dict) -> Dict:
        \"\"\"Kiểm tra TCP\"\"\"
        import socket
        
        host = target.get('host')
        port = target.get('port')
        timeout = target.get('timeout', 5)
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            
            start_time = time.time()
            result = sock.connect_ex((host, port))
            response_time = time.time() - start_time
            
            sock.close()
            
            return {
                'status': 'healthy' if result == 0 else 'unhealthy',
                'response_time': response_time,
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'status': 'unhealthy',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def check_all(self, targets: List[Dict]) -> Dict:
        \"\"\"Kiểm tra tất cả\"\"\"
        results = {}
        for target in targets:
            name = target.get('name', 'unknown')
            results[name] = self.check_health(target)
        return results
    
    def get_health_summary(self, results: Dict) -> Dict:
        \"\"\"Lấy tóm tắt\"\"\"
        total = len(results)
        healthy = len([r for r in results.values() if r.get('status') == 'healthy'])
        unhealthy = len([r for r in results.values() if r.get('status') == 'unhealthy'])
        
        return {
            'total': total,
            'healthy': healthy,
            'unhealthy': unhealthy,
            'health_percent': (healthy / total * 100) if total > 0 else 0
        }
