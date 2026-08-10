\"\"\"
Helper Utilities
\"\"\"
from datetime import datetime
import hashlib

def generate_id(prefix: str = \"\") -> str:
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    hash_str = hashlib.md5(str(datetime.now().timestamp()).encode()).hexdigest()[:6]
    return f\"{prefix}_{timestamp}_{hash_str}\" if prefix else f\"{timestamp}_{hash_str}\"

def format_date(date_str: str, format: str = \"%Y-%m-%d %H:%M:%S\") -> str:
    try:
        dt = datetime.fromisoformat(date_str)
        return dt.strftime(format)
    except:
        return date_str

def bytes_to_mb(bytes_value: int) -> float:
    return round(bytes_value / (1024 * 1024), 2)
