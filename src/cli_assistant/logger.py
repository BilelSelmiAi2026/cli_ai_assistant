# Structured logging system configuration
"""Structured logging configuration for internal operations."""

import logging
import sys


def setup_logger(name: str = "cli_assistant", level: int = logging.INFO) -> logging.Logger:
    """Configure and return structured system logger."""
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(level)
        handler = logging.StreamHandler(sys.stderr)
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s:%(funcName)s:%(lineno)d - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()
