# src/delivery_risk/logging_utils.py
"""Consistent logging setup for modules, notebooks, DAGs, and the producer.

Use `get_logger(__name__)` everywhere instead of `print`. Logs carry a timestamp,
level, and module name, which is what you search on when a scheduled job fails.
"""

from __future__ import annotations

import logging
import sys

LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s: %(message)s"
_HANDLER_NAME = "delivery_risk_stream"


def configure_logging(level: str = "INFO") -> None:
    """Attach one stdout handler to the root logger. Safe to call repeatedly.

    Calling it twice (common when a notebook cell re-runs) does not add a
    duplicate handler, so log lines are never printed twice.

    Args:
        level: Logging level name, e.g. "INFO" or "DEBUG".
    """
    root = logging.getLogger()
    root.setLevel(level.upper())
    if any(h.get_name() == _HANDLER_NAME for h in root.handlers):
        return
    handler = logging.StreamHandler(sys.stdout)
    handler.set_name(_HANDLER_NAME)
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    root.addHandler(handler)


def get_logger(name: str) -> logging.Logger:
    """Return a module logger.

    Args:
        name: Usually `__name__` of the calling module.

    Returns:
        A `logging.Logger` that inherits the root configuration.
    """
    return logging.getLogger(name)
