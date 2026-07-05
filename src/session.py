import httpx

from config import REQUEST_TIMEOUT


def create_session(headers):
    """
    Creates and returns a reusable HTTP client.
    """

    client = httpx.Client(
        headers=headers,
        timeout=REQUEST_TIMEOUT,
        follow_redirects=True
    )

    return client