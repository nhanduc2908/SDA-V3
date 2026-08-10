"""Constants - Hằng số cho API Gateway của SDA."""

from enum import Enum

# Số phiên bản API
API_VERSION_COUNT = 5

# Danh sách phiên bản API
API_VERSIONS = ["v1", "v2", "v3", "v4", "v5"]

# Phiên bản dùng secret key (KHÔNG dùng api key)
SECRET_KEY_VERSION = "v5"

# Tiền tố route API
API_PREFIX = "/api"

# Header xác thực
HEADER_API_KEY = "X-API-Key"
HEADER_SECRET_KEY = "X-Secret-Key"
HEADER_AUTHORIZATION = "Authorization"
HEADER_TOKEN = "X-Access-Token"


class AuthType(str, Enum):
    """Loại xác thực."""

    NONE = "none"
    API_KEY = "api_key"
    SECRET_KEY = "secret_key"
    TOKEN = "token"


class RouteMethod(str, Enum):
    """Phương thức HTTP."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"


class RateLimitStrategy(str, Enum):
    """Chiến lược giới hạn tốc độ."""

    FIXED_WINDOW = "fixed_window"
    SLIDING_WINDOW = "sliding_window"
    TOKEN_BUCKET = "token_bucket"


# Giới hạn mặc định
DEFAULT_RATE_LIMIT = 100  # requests / phút
DEFAULT_WINDOW_SECONDS = 60

# Trạng thái
STATUS_OK = 200
STATUS_CREATED = 201
STATUS_UNAUTHORIZED = 401
STATUS_FORBIDDEN = 403
STATUS_NOT_FOUND = 404
STATUS_TOO_MANY = 429
