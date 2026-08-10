\"\"\"
STAGING - Cau hinh moi truong staging
\"\"\"

config = {
    'app': {
        'name': 'SDA System (Staging)',
        'version': '2.0.0',
        'env': 'staging',
        'debug': True,
    },
    'database': {
        'host': 'staging-db.sda.com',
        'port': 5432,
        'database': 'sda_staging',
        'username': 'sda_staging_user',
        'password': '',
        'pool_size': 10,
    },
    'api': {
        'host': '0.0.0.0',
        'port': 8000,
        'debug': True,
        'secret_key': '',
        'allowed_origins': ['https://staging.sda.com'],
        'rate_limit': 500,
    },
    'logging': {
        'level': 'INFO',
        'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        'file': 'logs/sda_staging.log',
        'max_size': 50 * 1024 * 1024,
        'backup_count': 5,
    },
    'security': {
        'jwt_secret': '',
        'jwt_expiry': 86400,
        'bcrypt_rounds': 12,
    },
    'feature_flags': {
        'enable_ai': True,
        'enable_ml': True,
        'enable_analytics': True,
        'enable_audit': True,
    }
}
