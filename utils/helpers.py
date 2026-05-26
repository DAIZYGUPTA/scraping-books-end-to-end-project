def safe_filename(text):

    return (
        text
        .replace("/", "_")
        .replace("\\", "_")
        .replace(":", "_")
        .replace("*", "_")
        .replace("?", "_")
    )


def shorten_text(
    text,
    max_length=40
):

    if len(text) <= max_length:
        return text

    return text[:max_length] + "..."