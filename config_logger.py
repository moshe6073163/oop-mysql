import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] | %(asctime)s | %(message)s",
    handlers=[ 
        logging.StreamHandler(),
        logging.FileHandler(".\logs\system.log", "a")
    ]
)

logger = logging.getLogger(__name__)