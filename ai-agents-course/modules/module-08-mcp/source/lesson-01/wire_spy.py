# wire_spy.py: sits between client and server and records every message (one JSON per line)
import subprocess
import sys
import threading

log = open("wire.log", "w", encoding="utf-8")
server = subprocess.Popen([sys.executable, *sys.argv[1:]], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def pump(src, dst, arrow):
    for line in src:
        log.write(f"{arrow} {line.decode().strip()}\n")
        log.flush()
        dst.write(line)
        dst.flush()


threading.Thread(target=pump, args=(server.stdout, sys.stdout.buffer, "<-"), daemon=True).start()
pump(sys.stdin.buffer, server.stdin, "->")
