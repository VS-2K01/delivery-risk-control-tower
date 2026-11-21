# tests/unit/test_logging_utils.py
import logging
from collections.abc import Iterator

import pytest

from delivery_risk.logging_utils import _HANDLER_NAME, configure_logging, get_logger


@pytest.fixture
def clean_root_logger() -> Iterator[logging.Logger]:
    root = logging.getLogger()
    saved_handlers, saved_level = root.handlers[:], root.level
    root.handlers = [h for h in root.handlers if h.get_name() != _HANDLER_NAME]
    yield root
    root.handlers, root.level = saved_handlers, saved_level


def _our_handlers(root: logging.Logger) -> list[logging.Handler]:
    return [h for h in root.handlers if h.get_name() == _HANDLER_NAME]


def test_configure_logging_is_idempotent(clean_root_logger: logging.Logger) -> None:
    configure_logging("INFO")
    configure_logging("INFO")
    assert len(_our_handlers(clean_root_logger)) == 1


def test_configure_logging_sets_level(clean_root_logger: logging.Logger) -> None:
    configure_logging("debug")
    assert clean_root_logger.level == logging.DEBUG


def test_get_logger_returns_named_logger() -> None:
    assert get_logger("delivery_risk.silver").name == "delivery_risk.silver"
