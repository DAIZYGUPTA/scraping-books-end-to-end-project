def is_valid_price(price):

    try:

        float(price)

        return True

    except:

        return False


def is_non_empty(text):

    return bool(
        text and text.strip()
    )