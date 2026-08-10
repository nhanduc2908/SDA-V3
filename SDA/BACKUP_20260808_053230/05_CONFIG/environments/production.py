\"\"\"
PRODUCTION - Cau hinh moi truong san xuat
\"\"\"

config = {
    'app': {
        'name': 'SDA System',
        'version': '2.0.0',
        'env': 'production',
        'debug': False,
    },
    'database': {
        'host': '',
        'port': '',
        'database': '',
        'username': '',
        'password': '',
        'pool_size': '',
    },
    'api': {
        'host': '0.0.0.0',
        'port': '',
        'debug': False,
        'secret_key': '',
        'allowed_origins': [''],
        'rate_limit': 100,
    },
    'logging': {
        'level': 'WARNING',
        'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        'file': '/var/log/sda/sda.log',
        'max_size': 100 * 1024 * 1024,
        'backup_count': 10,
    },
    'security': {
        'jwt_secret': '',
        'jwt_expiry': '',
        'bcrypt_rounds': 12,
    },
    'monitoring': {
        'enabled': True,
        'metrics': True,
        'tracing': True,
    },
    'feature_flags': {
        'enable_ai': False,
        'enable_ml': False,
        'enable_analytics': True,
        'enable_audit': True,
    }
}
