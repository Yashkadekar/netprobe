import logging
import sys

def setup_logging():
    logging_level = logging.DEBUG
    
    logging.basicConfig(
        level=logging_level,
        format="%(asctime)s - [%(levelname)s] - %(name)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

logger = logging.getLogger("cybershield.engine")
