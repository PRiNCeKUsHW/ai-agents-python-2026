# show_message.py: print one real message from wire.log (run peek_wire.py first)
import json

for line in open("wire.log", encoding="utf-8"):
    arrow, raw = line.split(" ", 1)
    msg = json.loads(raw)
    if msg.get("method") == "tools/call":
        msg["params"].pop("_meta", None)  # protocol bookkeeping: version, client info
        print(json.dumps(msg, indent=2))
