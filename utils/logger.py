"""
Logging configuration for the Content Generation Pipeline.
Provides consistent logging across all modules.
"""

import os
import logging
from datetime import datetime
from config import Config


def setup_logger(name: str, log_level: str = None) -> logging.Logger:
    """
    Set up and configure a logger for a given module.

    Args:
        name: The name for the logger (typically __name__)
        log_level: Optional override for log level

    Returns:
        Configured Logger instance
    """
    logger = logging.getLogger(name)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    # Set log level
    level = log_level or Config.LOG_LEVEL
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Create formatters
    detailed_formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console_formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%H:%M:%S"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # File handler
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, Config.LOG_FILE)

    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(detailed_formatter)
    logger.addHandler(file_handler)

    return logger

