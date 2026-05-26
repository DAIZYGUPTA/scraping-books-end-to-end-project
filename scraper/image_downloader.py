import os
import requests

from config.settings import IMAGE_FOLDER
from utils.helpers import safe_filename

os.makedirs(
    IMAGE_FOLDER,
    exist_ok=True
)


def download_image(
    image_url,
    title
):

    try:

        response = requests.get(
            image_url
        )

        safe_title =  safe_filename(title)

        image_path = (
            f"{IMAGE_FOLDER}/{safe_title}.jpg"
        )

        with open(
            image_path,
            "wb"
        ) as file:

            file.write(
                response.content
            )

        return image_path

    except Exception:

        return None