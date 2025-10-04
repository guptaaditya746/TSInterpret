import logging
import sys
import threading
from logging.handlers import RotatingFileHandler

from rich.logging import RichHandler

LOG_FILE_PATH = "tsinterpret.log"

# Use threading.local to store context information in a thread-safe way.
# This is crucial for web servers or multi-threaded applications where
# each thread might have a different context (e.g., a unique request_id).
_log_context = threading.local()


class ContextFilter(logging.Filter):
    """
    A logging filter that injects contextual information into the log record.
    It retrieves context from a thread-local storage.
    """

    def filter(self, record):
        # Set a default value for the context attribute if it's not present.
        record.experiment_id = getattr(_log_context, "experiment_id", "N/A")
        # You can add more context variables here, e.g.:
        # record.request_id = getattr(_log_context, 'request_id', 'N/A')
        return True


def set_log_context(experiment_id=None):
    """
    Sets the context for the current thread's logger.

    Args:
        experiment_id (str, optional): The experiment ID to add to the context.
    """
    _log_context.experiment_id = experiment_id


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
        "%(asctime)s - [%(experiment_id)s] - %(name)s - %(levelname)s - %(message)s"
    )

    # Set up handlers
    console_handler = RichHandler(rich_tracebacks=True, show_path=False)
    file_handler = RotatingFileHandler(
        LOG_FILE_PATH, maxBytes=10 * 1024 * 1024, backupCount=5
    )  # 10 MB per file, 5 backups
    file_handler.setFormatter(file_formatter)
    # Add our custom filter to the file handler
    file_handler.addFilter(ContextFilter())

    # Add handlers to the root logger
    log.addHandler(console_handler)
    log.addHandler(file_handler)




    '''
    import logging
import uuid
from TSInterpret.logging_config import setup_logging, set_log_context
from TSInterpret.InterpretabilityModels.counterfactual import SETSCF 
# Assume other necessary imports are here

# 1. Set up the logging system once
setup_logging(level=logging.INFO)

# Get a logger for the current module
logger = logging.getLogger(__name__)

# --- Start of Experiment 1 ---
experiment_1_id = f"exp-{uuid.uuid4().hex[:8]}"
logger.info(f"Starting experiment {experiment_1_id}...")

# 2. Set the context for this experiment
set_log_context(experiment_id=experiment_1_id)

# Now, any log message from anywhere in your code will have the context.
# For example, let's imagine we are running the SETSCF explainer.
# The log messages inside SETSCF will now include the experiment_id.
# (This is a conceptual example, replace with your actual code)
try:
    # model, data, ... = load_your_data()
    # explainer = SETSCF(model, data, backend='PYT', mode='feat', ...)
    # explainer.fit()
    # cf, label = explainer.explain(instance)
    logger.info("Explanation for experiment 1 completed successfully.")
except Exception as e:
    logger.error("Experiment 1 failed!", exc_info=True)

# --- Start of Experiment 2 ---
# It's good practice to clear or reset the context between independent runs.
set_log_context(experiment_id=None) # Clears the context for the next run

experiment_2_id = f"exp-{uuid.uuid4().hex[:8]}"
logger.info(f"Starting experiment {experiment_2_id}...")
set_log_context(experiment_id=experiment_2_id)

# ... run your second experiment ...
logger.info("Explanation for experiment 2 completed successfully.")

# Clear the context at the end
set_log_context(experiment_id=None)

    '''