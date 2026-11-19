import os, sys, time, json
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "heartbeat.log")
pid = os.getpid()
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"pid.{sys.argv[1]}.txt"), "w") as f:
    f.write(str(pid))
while True:
    with open(out, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} pid={pid} route={sys.argv[1]}\n")
        f.flush()
        os.fsync(f.fileno())
    time.sleep(3)
