import httpx
import time
import json

URL = "https://www.binance.com/bapi/futures/v1/friendly/future/copy-trade/lead-portfolio/order-history"

PORTFOLIO_ID = "5075281354358777856"

# ============================================================
# PASTE YOUR WORKING HEADERS HERE
# ============================================================
HEADERS = {
    # <-- Paste your current working headers here
}

last_order_time = None
index_value = None

print("=" * 50)
print(" Binance Trade Detector Started")
print("=" * 50)

while True:

    try:

        payload = {
            "portfolioId": PORTFOLIO_ID,
            "pageSize": 1
        }

        # After first request, send the latest indexValue
        if index_value is not None:
            payload["indexValue"] = index_value

        response = httpx.post(
            URL,
            json=payload,
            headers=HEADERS,
            timeout=10
        )

        data = response.json()

        # Print any Binance error so we know exactly why it failed
        if not data.get("success", False):
            print("\n========== BINANCE ERROR ==========")
            print(json.dumps(data, indent=4))
            print("===================================\n")
            time.sleep(2)
            continue

        # Save latest indexValue
        if "data" in data and "indexValue" in data["data"]:
            index_value = data["data"]["indexValue"]

        trades = data["data"]["list"]

        if len(trades) == 0:
            time.sleep(1)
            continue

        trade = trades[0]

        if trade["orderTime"] != last_order_time:

            last_order_time = trade["orderTime"]

            print("\n" + "=" * 50)
            print(" NEW TRADE DETECTED")
            print("=" * 50)
            print("Symbol      :", trade["symbol"])
            print("Side        :", trade["side"])
            print("Position    :", trade["positionSide"])
            print("Order Type  :", trade["type"])
            print("Quantity    :", trade["executedQty"])
            print("Price       :", trade["avgPrice"])
            print("Order Time  :", trade["orderTime"])
            print("=" * 50)

        time.sleep(1)

    except Exception as e:
        import traceback
        print("\n========== PYTHON ERROR ==========")
        traceback.print_exc()
        print("==================================\n")
        time.sleep(2)