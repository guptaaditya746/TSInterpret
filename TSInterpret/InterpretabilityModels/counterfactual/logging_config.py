import logging
import sys
from logging.handlers import RotatingFileHandler

from rich.logging import RichHandler

LOG_FILE_PATH = "tsinterpret.log"


def setup_logging(level=logging.INFO):
    """
    Set up a centralized logging system for the TSInterpret project.

    Configures two handlers:
    1. A RichHandler for colorful, formatted output to the console.
    2. A RotatingFileHandler to save logs to a file (`tsinterpret.log`)
       with rotation.

    Args:
        level (int): The minimum logging level to be processed.
                     Defaults to logging.INFO.
    """
    # Get the root logger
    log = logging.getLogger()
    log.setLevel(level)

    # Prevent the root logger from sending messages to the console twice
    if log.hasHandlers():
        log.handlers.clear()

    # Formatter for the file handler
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Set up handlers
    console_handler = RichHandler(rich_tracebacks=True, show_path=False)
    file_handler = RotatingFileHandler(LOG_FILE_PATH, maxBytes=10 * 1024 * 1024, backupCount=5) # 10 MB per file, 5 backups
    file_handler.setFormatter(file_formatter)

    # Add handlers to the root logger
    log.addHandler(console_handler)
    log.addHandler(file_handler)