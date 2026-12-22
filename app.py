import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False, sort_keys=True)
    os.replace(file.name, path)


def run(folder, command):
    state = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(state, data)
        return data
    data = json.loads(state.read_text(encoding="utf-8")) if state.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(state, data)
    return output
STATE = "open-service-quotes.json"

def handle(data, action, key, *args):
    quotes = data.setdefault("quotes", {})
    quote = quotes.setdefault(key, {"lines":{}, "accepted":False})
    if action == "line" and len(args) == 3 and not quote["accepted"]:
        label, raw_qty, raw_price = args
        qty, price = int(raw_qty), int(raw_price)
        if qty < 1 or price < 0:
            raise ValueError("invalid line")
        quote["lines"][label] = [qty, price]
        return quote["lines"][label]
    if action == "total" and not args:
        return sum(qty*price for qty,price in quote["lines"].values())
    if action == "accept" and not args and quote["lines"]:
        quote["accepted"] = True
        return "accepted"
    raise ValueError("invalid operation")


if __name__ == "__main__":
    print("open-service-quotes")
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError) as error:
            print("Check input or local data:", type(error).__name__)
