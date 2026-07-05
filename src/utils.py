import json


def pretty(data):
    """
    Pretty print JSON data.
    """
    print(json.dumps(data, indent=4))


def get_latest_trade(response):
    """
    Returns the newest trade or None.
    """

    if not response.get("success"):
        return None

    data = response.get("data", {})
    trades = data.get("list", [])

    if len(trades) == 0:
        return None

    return trades[0]