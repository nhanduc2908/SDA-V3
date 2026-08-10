\"\"\"
CONFIG VALIDATOR - Validate cau hinh
\"\"\"

from typing import Dict, Any, List


class ConfigValidator:
    @classmethod
    def validate(cls, config: Dict[str, Any]) -> bool:
        errors = []
        required_sections = ['database', 'api', 'logging']
        for section in required_sections:
            if section not in config:
                errors.append(f"Missing required section: {section}")
        if 'database' in config:
            db_errors = cls._validate_database(config['database'])
            errors.extend(db_errors)
        if 'api' in config:
            api_errors = cls._validate_api(config['api'])
            errors.extend(api_errors)
        if errors:
            raise ValueError(f"Config validation failed:\n" + "\n".join(errors))
        return True
    
    @classmethod
    def _validate_database(cls, config: Dict[str, Any]) -> List[str]:
        errors = []
        required_fields = ['host', 'port', 'database', 'username']
        for field in required_fields:
            if field not in config:
                errors.append(f"Missing database field: {field}")
        if 'port' in config:
            port = config['port']
            if not isinstance(port, int) or port < 1 or port > 65535:
                errors.append(f"Invalid database port: {port}")
        return errors
    
    @classmethod
    def _validate_api(cls, config: Dict[str, Any]) -> List[str]:
        errors = []
        required_fields = ['host', 'port', 'secret_key']
        for field in required_fields:
            if field not in config:
                errors.append(f"Missing API field: {field}")
        if 'port' in config:
            port = config['port']
            if not isinstance(port, int) or port < 1 or port > 65535:
                errors.append(f"Invalid API port: {port}")
        if 'secret_key' in config:
            secret = config['secret_key']
            if len(str(secret)) < 32:
                errors.append("Secret key must be at least 32 characters")
        return errors
