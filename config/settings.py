import os

from dotenv import load_dotenv

load_dotenv()

HEADLESS = os.getenv(
    "HEADLESS",
    "False"
) == "True"

REQUEST_DELAY = int(
    os.getenv(
        "REQUEST_DELAY",
        1
    )
)

MAX_RETRIES = int(
    os.getenv(
        "MAX_RETRIES",
        3
    )
)

EXPORT_FOLDER = os.getenv(
    "EXPORT_FOLDER",
    "exports"
)

IMAGE_FOLDER = os.getenv(
    "IMAGE_FOLDER",
    "images"
)

LOG_FOLDER = os.getenv(
    "LOG_FOLDER",
    "logs"
)