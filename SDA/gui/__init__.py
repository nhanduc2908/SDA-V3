# ============================================================
# SDA GUI Package
# ============================================================

from importlib import import_module

from .systems_config import SYSTEMS, SYSTEM_GROUPS, HUB_SYSTEM
from .system_registry import SystemRegistry, get_registry

_LAZY_EXPORTS = {
    'LoginWindow': ('.login_window', 'LoginWindow'),
    'MainWindow': ('.main_window', 'MainWindow'),
    'SystemsDashboard': ('.systems_dashboard', 'SystemsDashboard'),
    'AIAnalysis': ('.ai_analysis', 'AIAnalysis'),
    'get_ai_analysis': ('.ai_analysis', 'get_ai_analysis'),
    'AIDashboard': ('.ai_dashboard', 'AIDashboard'),
    'AIAssistant': ('.ai_assistant', 'AIAssistant'),
    'get_assistant': ('.ai_assistant', 'get_assistant'),
    'show_system_detail': ('.system_detail', 'show_system_detail'),
}


def __getattr__(name):
    """Nạp UI theo nhu cầu để catalog/HUB chạy được ở môi trường headless."""
    target = _LAZY_EXPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attribute = target
    value = getattr(import_module(module_name, __name__), attribute)
    globals()[name] = value
    return value


def __dir__():
    return sorted(set(globals()) | set(__all__))

__all__ = [
    'LoginWindow', 'MainWindow', 'SystemsDashboard', 'AIDashboard',
    'SystemRegistry', 'get_registry',
    'SYSTEMS', 'SYSTEM_GROUPS', 'HUB_SYSTEM',
    'AIAnalysis', 'get_ai_analysis',
    'AIAssistant', 'get_assistant',
    'show_system_detail',
]
