from datetime import datetime


def line():
    print("=" * 60)


def log(message):
    now = datetime.now().strftime("%H:%M:%S")
    print(f"[{now}] {message}")


def new_trade(trade):
    line()
    print("🚀 NEW TRADE DETECTED")
    line()

    print(f"Symbol      : {trade.get('symbol')}")
    print(f"Side        : {trade.get('side')}")
    print(f"Position    : {trade.get('positionSide')}")
    print(f"Order Type  : {trade.get('type')}")
    print(f"Quantity    : {trade.get('executedQty')}")
    print(f"Price       : {trade.get('avgPrice')}")
    print(f"Order Time  : {trade.get('orderTime')}")

    line()
    print()