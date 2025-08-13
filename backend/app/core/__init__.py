try:
    from .config import settings as settings
except Exception:
    settings = None

__all__ = ["settings"]

