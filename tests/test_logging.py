# tests/test_logging.py
import logging
import io

def test_logging_output(caplog):
    import app
    with caplog.at_level(logging.INFO):
        app.app.logger.info("Test log message")
        assert "Test log message" in caplog.text
