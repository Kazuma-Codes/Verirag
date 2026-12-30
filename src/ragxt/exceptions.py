"""Typed exception hierarchy for ragxt."""
from __future__ import annotations

class VeriragError(Exception):
    """Base exception for all Verirag errors."""

class   ConfigErorr(VeriragError):
    """Raised when configuration loading or validation fails."""

class DatasetError(VeriragError):
    """Raised when loading or adapting a dataset fails."""

class VectorStoreError(VeriragError):
    """Raised when initializing or querying a vector store fails."""

class EvaluationError(VeriragError):
    """Raised when metric or trace evaluation fails."""

class CacheError(VeriragError):
    """Raised when reading from or writing to the disk cache fails."""

class OptimizationError(VeriragError):
    """Raised when an optimization experiment encounters a fatal error."""

class ReportError(VeriragError):
    """Raised when generating a leaderboard or summary report fails."""
