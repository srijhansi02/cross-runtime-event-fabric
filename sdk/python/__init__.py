# Expose the core SDK client directly at the package root namespace level
from .client import EventFabricClient

__all__ = ["EventFabricClient"]