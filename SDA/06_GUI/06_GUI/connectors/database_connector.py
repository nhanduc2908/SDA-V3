import sqlite3

class DatabaseConnector:
    def __init__(self, config):
        self.config = config
        self.status_message = "Initializing..."
    
    def get_name(self):
        return "Database"
    
    def check_connection(self):
        try:
            db_type = self.config.get('type', 'sqlite')
            if db_type == 'sqlite':
                conn = sqlite3.connect(self.config.get('path', 'data/app.db'))
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                conn.close()
                self.status_message = "SQLite connected"
                return 'connected'
            else:
                self.status_message = "Only SQLite supported"
                return 'unknown'
        except Exception as e:
            self.status_message = f"Error: {str(e)}"
            return 'error'
    
    def get_status_message(self):
        return self.status_message
    
    def get_details(self):
        return {
            'type': self.config.get('type', 'unknown'),
            'path': self.config.get('path', ''),
            'message': self.status_message
        }
