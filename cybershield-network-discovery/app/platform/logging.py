import logging
import sys

def setup_platform_logger(name: str = "cybershield.platform") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.formatters = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] - %(name)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger

platform_logger = setup_platform_logger()
