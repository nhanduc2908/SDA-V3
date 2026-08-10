APP_CONFIG = {
    'app_name': 'Enterprise Management System',
    'version': '1.0.0',
    'window_size': '1200x700',
    'theme': {
        'primary': '#2c3e50',
        'secondary': '#3498db',
        'success': '#27ae60',
        'danger': '#e74c3c',
        'warning': '#f39c12'
    },
    'database': {
        'type': 'sqlite',
        'path': 'data/app.db',
        'host': 'localhost',
        'user': 'root',
        'password': '',
        'database': 'app_db'
    },
    'api': {
        'base_url': 'http://localhost:5000',
        'timeout': 5,
        'api_key': '',
        'endpoints': {
            'health': '/health',
            'status': '/status',
            'data': '/api/data'
        }
    },
    'services': [
        {
            'name': 'Redis Cache',
            'type': 'port',
            'host': 'localhost',
            'port': 6379
        },
        {
            'name': 'RabbitMQ',
            'type': 'port',
            'host': 'localhost',
            'port': 5672
        },
        {
            'name': 'PostgreSQL',
            'type': 'port',
            'host': 'localhost',
            'port': 5432
        }
    ],
    'network': {
        'hosts': [
            {'name': 'Gateway', 'host': '192.168.1.1'},
            {'name': 'DNS Server', 'host': '8.8.8.8'},
            {'name': 'Google', 'host': 'google.com'}
        ],
        'timeout': 2
    },
    'logging': {
        'level': 'INFO',
        'file': 'logs/app.log',
        'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    },
    'security': {
        'max_login_attempts': 5,
        'lockout_duration': 300,  # giây
        'session_timeout': 3600,   # giây
        'encryption_key': 'your-secret-key-here'
    }
}
