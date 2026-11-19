import subprocess, sys, os
route = sys.argv[1]; flags = int(sys.argv[2], 0)
HERE = os.path.dirname(os.path.abspath(__file__))
log = open(os.path.join(HERE, f"spawn.{route}.out"), "w")
try:
    p = subprocess.Popen([sys.executable, os.path.join(HERE, "heartbeat.py"), route],
        creationflags=flags, stdin=subprocess.DEVNULL, stdout=log,
        stderr=subprocess.STDOUT, cwd=HERE, close_fds=True)
    print(f"OK route={route} child_pid={p.pid} flags={hex(flags)}")
    print(f"exe={sys.executable}")
except OSError as e:
    print(f"FAILED route={route} flags={hex(flags)} winerror={getattr(e,'winerror',None)} errno={getattr(e,'errno',None)}")
    print(f"literal_error={e}")
