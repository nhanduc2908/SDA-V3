import requests

class APIConnector:
    def __init__(self, config):
        self.config = config
        self.status_message = "Initializing..."
        self.session = requests.Session()
    
    def get_name(self):
        return "API Server"
    
    def check_connection(self):
        try:
            base_url = self.config.get('base_url', 'http://localhost:5000')
            timeout = self.config.get('timeout', 5)
            response = self.session.get(f"{base_url}/health", timeout=timeout)
            if response.status_code == 200:
                self.status_message = "API running"
                return 'connected'
            else:
                self.status_message = f"Status: {response.status_code}"
                return 'error'
        except requests.exceptions.Timeout:
            self.status_message = "Timeout"
            return 'error'
        except requests.exceptions.ConnectionError:
            self.status_message = "Cannot connect - Server offline"
            return 'disconnected'
        except Exception as e:
            self.status_message = f"Error: {str(e)}"
            return 'error'
    
    def get_status_message(self):
        return self.status_message
    
    def get_details(self):
        return {
            'base_url': self.config.get('base_url', ''),
            'timeout': self.config.get('timeout', 5),
            'message': self.status_message
        }
