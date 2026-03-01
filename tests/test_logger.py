import logging

from engine.logger import configure_logger, get_logger


def test_get_logger_returns_named_logger() -> None:
    logger = get_logger("engine.test")
    assert logger.name == "engine.test"


def test_configure_logger_sets_root_level() -> None:
    configure_logger(level=logging.DEBUG)
    assert logging.getLogger().isEnabledFor(logging.DEBUG)
