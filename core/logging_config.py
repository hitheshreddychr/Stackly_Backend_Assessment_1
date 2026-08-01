# File: logging_config.py - Provides a standardized log format to help monitor application startup, requests, and errors.


# Import Required Library
import logging


# Configure Logging - Sets the logging level and defines the log message format.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Create Logger Instance -  Used throughout the application to record log messages.
logger = logging.getLogger(__name__)