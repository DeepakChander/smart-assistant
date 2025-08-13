try:
    from .v1 import router as router
except Exception:  # underlying router may not be implemented yet
    router = None

__all__ = ["router"]

