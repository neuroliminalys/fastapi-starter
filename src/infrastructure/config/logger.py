import logging


def logger_config(debug: bool) -> None:
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=(level),
        format="%(levelname)s: %(asctime)s [%(name)s] => %(message)s",
    )
