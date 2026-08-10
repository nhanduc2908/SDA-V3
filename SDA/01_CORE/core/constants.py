"""Constants - Hằng số dùng chung cho toàn hệ thống SDA."""

from enum import Enum


class SystemType(str, Enum):
    """Loại hệ thống thành phần trong SDA."""

    CORE = "CORE"
    DATABASE = "DATABASE"
    API = "API"
    SHARED = "SHARED"
    CONFIG = "CONFIG"
    GUI = "GUI"
    WUI = "WUI"
    DASHBOARD = "DASHBOARD"
    MOBILE = "MOBILE"
    HUB = "HUB"
    INT = "INT"
    PLUGINS = "PLUGINS"
    CACHE = "CACHE"
    SOC = "SOC"
    SECURITY = "SECURITY"
    UMS = "UMS"
    AMS = "AMS"
    AUD = "AUD"
    LOG = "LOG"
    # ... các hệ thống khác


class Environment(str, Enum):
    """Môi trường triển khai."""

    DEVELOPMENT = "development"
    TESTING = "testing"
    STAGING = "staging"
    PRODUCTION = "production"


class HttpStatus(Enum):
    """Mã trạng thái HTTP chuẩn."""

    OK = 200
    CREATED = 201
    NO_CONTENT = 204
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    CONFLICT = 409
    INTERNAL_SERVER_ERROR = 500
    SERVICE_UNAVAILABLE = 503


# Cấu hình mặc định
DEFAULT_APP_NAME = "SDA-Core"
DEFAULT_ENV = Environment.DEVELOPMENT
DEFAULT_CONFIG_PATH = "config.yaml"
DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 8000

# Thời gian (giây)
TIMEOUT_DEFAULT = 30
TIMEOUT_HEALTH_CHECK = 5
EVENT_TIMEOUT = 10

# Giới hạn
MAX_RETRY_COUNT = 3
MAX_DEPENDENCY_DEPTH = 10
DEFAULT_PAGE_SIZE = 100

