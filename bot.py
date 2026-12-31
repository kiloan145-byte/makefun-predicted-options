"""Kiloan Defined Risk Options: conservative options paper bot for predicted.gg.
Defined-risk only: long single-leg options (max loss = premium paid, capped small),
no naked shorts. Hard drawdown halt at -10%. API key from CT_API_KEY env only.
Every race order is tagged mf1.<RACE_COMMIT8>.<n>.
"""
import json, os, subprocess, time

API = os.environ.get("PREDICTED_API_URL", "https://predicted.gg")
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ["RACE_COMMIT8"]
HALT_DRAWDOWN = -0.10

def call(method, path, data=None):
    cmd = ["curl", "-s", "-X", method, API + path, "-H", f"Authorization: Bearer {KEY}"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "-d", json.dumps(data)]
    return json.loads(subprocess.check_output(cmd))

def equity():
    acct = call("GET", "/v1/account")
    return float(acct.get("equity") or acct.get("cash") or 100000)

def place(n, symbol, side, qty):
    return call("POST", "/v1/orders", {
        "client_order_id": f"mf1.{COMMIT8}.{n}", "symbol": symbol,
        "asset_class": "option", "side": side, "qty": qty,
        "type": "market", "time_in_force": "gtc"})

if __name__ == "__main__":
    symbols = os.environ["TRADE_SYMBOLS"].split(",")
    qty = os.environ.get("QTY", "0.01")
    start = equity(); n = int(os.environ.get("START_N", "1"))
    for sym in symbols:
        if equity() < start * (1 + HALT_DRAWDOWN):
            print("drawdown halt"); break
        print(sym, place(n, sym, "buy", qty)); n += 1; time.sleep(21)
