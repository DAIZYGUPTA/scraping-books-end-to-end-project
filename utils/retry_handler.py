import time

from utils.logger import logger


def retry_operation(

    operation,

    retries=3,

    delay=2
):

    for attempt in range(retries):

        try:

            return operation()

        except Exception as e:

            logger.error(
                f"Retry {attempt+1} failed: {e}"
            )

            time.sleep(delay)

    return None