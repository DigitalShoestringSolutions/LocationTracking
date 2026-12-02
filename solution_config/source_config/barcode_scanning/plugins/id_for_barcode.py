import requests
import urllib.parse
import logging

logger = logging.getLogger(__name__)


def function(name, value, extra):
    resp = requests.get(f'http://{extra["endpoint"]}/id/get/{extra["type"]}?full&identifier={urllib.parse.quote(value,safe="")}')
    logger.debug(f"resp {resp}")
    if resp.status_code == 200:
        body = resp.json()
        logger.debug(f"body {body}")
        id = body.get("id")
        if body.get("individual") and id:
            return [id]
    return []
