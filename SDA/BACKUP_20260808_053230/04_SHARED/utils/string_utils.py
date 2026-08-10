\"\"\"
STRING UTILS - Xu ly chuoi nang cao
\"\"\"

import re, uuid, hashlib, random, string
from typing import Optional, List

class StringUtils:
    @staticmethod
    def generate_uuid() -> str:
        return str(uuid.uuid4())
    
    @staticmethod
    def generate_short_uuid(length: int = 8) -> str:
        return str(uuid.uuid4()).replace('-', '')[:length]
    
    @staticmethod
    def generate_random_string(length: int = 10) -> str:
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))
    
    @staticmethod
    def generate_otp(length: int = 6) -> str:
        return ''.join(random.choice(string.digits) for _ in range(length))
    
    @staticmethod
    def to_slug(text: str) -> str:
        if not text: return ""
        import unicodedata
        text = text.lower()
        text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('utf-8')
        text = re.sub(r'[^a-z0-9]+', '-', text)
        return text.strip('-')
    
    @staticmethod
    def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
        if not text: return ""
        if len(text) <= max_length: return text
        return text[:max_length].strip() + suffix
    
    @staticmethod
    def to_camel_case(text: str) -> str:
        if not text: return ""
        words = re.split(r'[_\s-]+', text)
        return words[0].lower() + ''.join(w.capitalize() for w in words[1:])
    
    @staticmethod
    def to_snake_case(text: str) -> str:
        if not text: return ""
        text = re.sub(r'([A-Z])', r'_\1', text)
        text = re.sub(r'[-\s]+', '_', text)
        return text.lower().strip('_')
    
    @staticmethod
    def to_pascal_case(text: str) -> str:
        if not text: return ""
        words = re.split(r'[_\s-]+', text)
        return ''.join(w.capitalize() for w in words)
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        phone = re.sub(r'[\s\-()]+', '', phone)
        pattern = r'^0[0-9]{9,11}$'
        return bool(re.match(pattern, phone))
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        pattern = r'^https?://[a-zA-Z0-9\-\.]+\.[a-zA-Z]{2,}(/.*)?$'
        return bool(re.match(pattern, url))
    
    @staticmethod
    def hash_string(text: str, algorithm: str = "sha256") -> str:
        if algorithm == "md5": return hashlib.md5(text.encode()).hexdigest()
        elif algorithm == "sha1": return hashlib.sha1(text.encode()).hexdigest()
        elif algorithm == "sha256": return hashlib.sha256(text.encode()).hexdigest()
        elif algorithm == "sha512": return hashlib.sha512(text.encode()).hexdigest()
        else: raise ValueError(f"Unsupported algorithm: {algorithm}")
    
    @staticmethod
    def mask_string(text: str, visible_start: int = 3, visible_end: int = 3) -> str:
        if not text or len(text) <= visible_start + visible_end: return text
        start = text[:visible_start]
        end = text[-visible_end:]
        return start + '*' * (len(text) - visible_start - visible_end) + end
    
    @staticmethod
    def extract_numbers(text: str) -> List[str]:
        return re.findall(r'\d+', text)
    
    @staticmethod
    def count_words(text: str) -> int:
        if not text: return 0
        return len(text.split())
