import logging
import os

# Folder where log files will be stored
LOG_FOLDER = "logs"

# Create the folder if it doesn't already exist
os.makedirs(LOG_FOLDER, exist_ok=True)

# Full path to the log file
LOG_FILE = os.path.join(LOG_FOLDER, "trading.log")

# Configure logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# Create a logger object that other files can import
logger = logging.getLogger(__name__)
