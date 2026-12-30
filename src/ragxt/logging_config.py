
from __future__ import annotations

import json 
import logging
import sys 
from datetime import datetime,timezone
from typing import Any 

class JsonFormatter(logging.Formatter):
    """Format log records as single-line JSON objects."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.now(tz=timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=False)

class TextFormatter(logging.Formatter):
    """Compact human-readable formatter."""
    def __init__(self) -> None:
        super().__init__(
            fmt = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
            datefmt="%H:%M:%S",
        )

def configure_logging(level: str= "INFO",json_logs: bool= False)-> None:
    """Configure the root Verirag logger.

    Parameters
    ----------
    level:
        Standard Python log level name (e.g., ``DEBUG``, ``INFO``, ``WARNING``).
    json_logs:
        When True, emit single-line JSON records suitable for log aggregation.
    """
    logger = logging.getLogger("ragxt")
    logger.setLevel(level.upper())
    logger.handlers.clear()
    logger.propagate = False

    handler = logging.StreamHandler(stream=sys.stderr)
    handler.setFormatter(JsonFormatter() if json_logs else TextFormatter())
    logger.addHandler(handler)

def get_logger(name:str)-> logging.Logger:
    """Return a child logger scoped under the ``Verirag`` namespace."""
    return logging.getLogger(name if name.startswith("Verirag") else f"Verirag.{name}")
