import os, sys, time, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "heartbeat.log")
PIDF = os.path.join(HERE, "hb-%d.pid" % 0)

tag = sys.argv[1] if len(sys.argv) > 1 else "nogtag"

with open(os.path.join(HERE, "hb-%s.pid" % tag), "w") as f:
    f.write(str(os.getpid()))

while True:
    line = "%s pid=%d tag=%s\n" % (datetime.datetime.now().isoformat(timespec="seconds"), os.getpid(), tag)
    with open(LOG, "a") as f:
        f.write(line)
        f.flush()
        os.fsync(f.fileno())
    time.sleep(5)
