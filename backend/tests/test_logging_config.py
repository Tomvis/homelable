"""The root logger runs at INFO; the noisy libraries under it must not."""
import logging

import pytest

from app.main import configure_logging

LOGGERS = ["", "app", "app.services.scanner", "httpx", "apscheduler"]


@pytest.fixture(autouse=True)
def _restore_levels():
    saved = {name: logging.getLogger(name).level for name in LOGGERS}
    yield
    for name, level in saved.items():
        logging.getLogger(name).setLevel(level)


@pytest.mark.parametrize("name", ["httpx", "apscheduler.scheduler", "apscheduler.executors.default"])
def test_routine_library_lines_are_dropped_and_warnings_kept(name):
    configure_logging()
    logger = logging.getLogger(name)
    assert not logger.isEnabledFor(logging.INFO)
    assert logger.isEnabledFor(logging.WARNING)


def test_app_info_lines_are_kept():
    configure_logging()
    assert logging.getLogger("app.core.scheduler").isEnabledFor(logging.INFO)
