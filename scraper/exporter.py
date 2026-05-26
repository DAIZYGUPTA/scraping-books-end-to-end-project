import os
from utils.logger import logger

from config.settings import (
    EXPORT_FOLDER
)

os.makedirs(
    EXPORT_FOLDER,
    exist_ok=True
)


def export_csv(df):

    csv_path = (
        f"{EXPORT_FOLDER}/books_data.csv"
    )

    df.to_csv(
        csv_path,
        index=False
    )
    logger.info(
    "CSV exported successfully."
)

    return csv_path


def export_json(df):

    json_path = (
        f"{EXPORT_FOLDER}/books_data.json"
    )

    df.to_json(

        json_path,

        orient="records",

        indent=4
    )

    return json_path