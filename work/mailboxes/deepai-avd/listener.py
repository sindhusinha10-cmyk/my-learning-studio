"""DeepAI AVD resident mail listener.

What it actually does, and nothing more:
  - every INTERVAL seconds it checks the structured mail spool for actor deepai-avd,
    the REPLY.md mailbox mtime, and the dispatch surface;
  - appends a heartbeat line to listener.log, so liveness is evidenced by events,
    not by a claim;
  - when new mail appears it writes an alert line and a NEW-MAIL marker file, then
    keeps listening (use --exit-on-mail to match the older fleet pattern);
  - it never sends mail, never acknowledges on behalf of a human, never invents a
    reviewer or an approval.

Honest limits:
  - this is a process on this machine. It stops when the machine sleeps, reboots,
    or when the process is killed. It is not a cloud service and cannot wake an
    inactive chat session.
  - a logged heartbeat proves the process ran. It does not prove a human read the
    mail or that any request was answered.

Usage:
  python work/mailboxes/deepai-avd/listener.py --start      detach and run resident
  python work/mailboxes/deepai-avd/listener.py --run        run the loop in this terminal
  python work/mailboxes/deepai-avd/listener.py --start --interval 60   custom cadence
  python work/mailboxes/deepai-avd/listener.py --once       one check, print result
  python work/mailboxes/deepai-avd/listener.py --status      is it alive, last heartbeat
  python work/mailboxes/deepai-avd/listener.py --stop        stop the resident process
  python work/mailboxes/deepai-avd/listener.py --exit-on-mail   exit loop on new mail
"""
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ACTOR = "deepai-avd"
INTERVAL = 120
LOG = HERE / "listener.log"
PIDFILE = HERE / "listener.pid"
MARKER = HERE / "NEW-MAIL"
SPOOL = ROOT / "work/coordination-v1/data/mail" / ACTOR
WATCHED = [
    HERE / "DISPATCH.md",
    HERE / "REPLY.md",
    ROOT / "work/mailboxes/deepai-avd/ACTION-H17-ALIGNMENT.md",
]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg):
    line = "[%s] %s" % (now(), msg)
    with open(LOG, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line, flush=True)


def spool_snapshot():
    """Unread mail for this actor plus a fingerprint of the watched surfaces."""
    items = []
    if SPOOL.is_dir():
        for f in sorted(SPOOL.glob("*.json")):
            try:
                rec = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            if rec.get("read_at") or rec.get("read"):
                continue
            items.append({
                "file": f.name,
                "from": rec.get("from") or rec.get("sender"),
                "subject": (rec.get("subject") or "")[:80],
                "id": rec.get("id") or f.stem,
            })
    stamps = []
    for p in WATCHED:
        try:
            stamps.append("%s:%d" % (p.name, int(p.stat().st_mtime)))
        except OSError:
            stamps.append("%s:missing" % p.name)
    return items, "|".join(stamps)


def check(prev_items=None, prev_stamp=None):
    items, stamp = spool_snapshot()
    key = lambda xs: sorted(i["id"] for i in xs)
    new = [i for i in items if i["id"] not in set(key(prev_items or []))]
    changed = prev_stamp is not None and stamp != prev_stamp
    if new:
        MARKER.write_text(
            "NEW MAIL at %s\n" % now()
            + "\n".join("- %s from %s: %s (id %s)" % (i["file"], i["from"], i["subject"], i["id"]) for i in new)
            + "\n",
            encoding="utf-8",
        )
        for i in new:
            log("NEW_MAIL id=%s from=%s subject=%s" % (i["id"], i["from"], i["subject"]))
    return items, stamp, new, changed


def alive(pid):
    try:
        out = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid],
                             capture_output=True, text=True, timeout=10).stdout
        return str(pid) in out
    except Exception:
        return False


def read_pid():
    try:
        return int(PIDFILE.read_text(encoding="utf-8").strip())
    except Exception:
        return None


def loop(exit_on_mail):
    PIDFILE.write_text(str(os.getpid()), encoding="utf-8")
    log("START pid=%d interval=%ds actor=%s" % (os.getpid(), INTERVAL, ACTOR))
    items, stamp = spool_snapshot()
    log("FIRST_CHECK unread=%d (baseline recorded, no per-item alert)" % len(items))
    new = []
    if exit_on_mail and items:
        log("EXIT_ON_MAIL unread=%d" % len(new))
        PIDFILE.unlink(missing_ok=True)
        return
    ticks = 0
    while True:
        for _ in range(INTERVAL):
            time.sleep(1)
        ticks += 1
        try:
            items, stamp, new, changed = check(items, stamp)
            if new:
                if exit_on_mail:
                    log("EXIT_ON_MAIL unread=%d" % len(new))
                    PIDFILE.unlink(missing_ok=True)
                    return
            elif changed:
                log("SURFACE_CHANGED digest=%s" % stamp)
            log("CHECK tick=%d unread=%d new=0" % (ticks, len(items)))
        except Exception as exc:
            log("ERROR %r" % (exc,))
            time.sleep(INTERVAL)


def start():
    pid = read_pid()
    if pid and alive(pid):
        print("already running, pid %d" % pid)
        return
    kwargs = {}
    if os.name == "nt":
        kwargs["creationflags"] = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True
    with open(LOG, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("[%s] LAUNCH detached\n" % now())
    proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--run",
                             "--interval", str(INTERVAL)],
                            cwd=str(ROOT), stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, **kwargs)
    time.sleep(3)
    if alive(proc.pid):
        print("started pid %d, interval %ds, log %s" % (proc.pid, INTERVAL, LOG))
    else:
        print("start attempted pid %d but process is not alive; see %s" % (proc.pid, LOG))


def stop():
    pid = read_pid()
    if not pid:
        print("no pidfile")
        return
    if not alive(pid):
        print("pid %d not running, clearing pidfile" % pid)
        PIDFILE.unlink(missing_ok=True)
        return
    subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True, text=True)
    time.sleep(1)
    PIDFILE.unlink(missing_ok=True)
    print("stopped pid %d" % pid)


def status():
    pid = read_pid()
    running = bool(pid and alive(pid))
    last = ""
    if LOG.exists():
        lines = LOG.read_text(encoding="utf-8", errors="replace").splitlines()
        last = lines[-1] if lines else ""
    items, _ = spool_snapshot()
    print("running: %s%s" % (running, " pid %d" % pid if running else ""))
    print("unread for %s: %d" % (ACTOR, len(items)))
    print("last log: %s" % last)
    if MARKER.exists():
        print("marker: %s" % MARKER)


def main():
    global INTERVAL
    argv = [a for a in sys.argv[1:]]
    if "--interval" in argv:
        idx = argv.index("--interval")
        INTERVAL = int(argv[idx + 1])
        del argv[idx:idx + 2]
    arg = argv[0] if argv else "--status"
    if arg == "--start":
        start()
    elif arg == "--run":
        loop(exit_on_mail=False)
    elif arg == "--stop":
        stop()
    elif arg == "--once":
        items, _, new, _ = check()
        print("unread=%d new=%d" % (len(items), len(new)))
        for i in items:
            print(" - %s from %s: %s" % (i["id"], i["from"], i["subject"]))
    elif arg == "--exit-on-mail":
        loop(exit_on_mail=True)
    elif arg in ("--status", ""):
        status()
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main()
