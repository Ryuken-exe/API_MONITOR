
from urllib.parse import urlparse


def check_url(url):

    if not isinstance(url, str) or not url.strip():
        return False

    try:
        parsed = urlparse(url.strip())

        return (
            parsed.scheme.lower() in ("http", "https")
            and bool(parsed.hostname)
            and parsed.port != 0
        )

    except ValueError:
        return False
