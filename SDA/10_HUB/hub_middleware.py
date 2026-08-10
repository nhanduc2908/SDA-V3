# hub_middleware.py
# Middleware cho HUB (tương thích ngược)

from .hub_manager import HubManager

# Export để tương thích với các import cũ
__all__ = ['HubManager', 'hub_middleware']

# Alias cho tương thích
hub_middleware = HubManager
