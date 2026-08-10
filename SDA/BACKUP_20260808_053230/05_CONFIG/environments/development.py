\"\"\"
DEVELOPMENT - Cau hinh moi truong phat trien
\"\"\"

config = {
    'app': {
        'name': 'SDA System (Development)',
        'version': '2.0.0',
        'env': 'development',
        'debug': True,
    },
    'database': {
        'host': 'localhost',
        'port': 5432,
        'database': 'sda_dev',
        'username': 'sda_dev_user',
        'password': 'dev_password_123',
        'pool_size': 5,
    },
    'api': {
        'host': '0.0.0.0',
        'port': 8000,
        'debug': True,
        'secret_key': 'dev_secret_key_1234567890123456',
        'allowed_origins': ['http://localhost:3000', 'http://localhost:8000'],
        'rate_limit': 1000,
    },
    'logging': {
        'level': 'DEBUG',
        'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        'file': 'logs/sda_dev.log',
        'max_size': 10 * 1024 * 1024,
        'backup_count': 3,
    },
    'security': {
        'jwt_secret': 'dev_jwt_secret_1234567890',
        'jwt_expiry': 86400,
        'bcrypt_rounds': 10,
    },
    'feature_flags': {
        'enable_ai': True,
        'enable_ml': True,
        'enable_analytics': True,
        'enable_audit': True,
    }
}
