import ctypes, ctypes.wintypes as w, subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
k = ctypes.WinDLL("kernel32", use_last_error=True)
k.CreateJobObjectW.restype = w.HANDLE
k.SetInformationJobObject.restype = w.BOOL
k.SetInformationJobObject.argtypes=[w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]
k.AssignProcessToJobObject.restype = w.BOOL
k.AssignProcessToJobObject.argtypes=[w.HANDLE, w.HANDLE]
class BASIC(ctypes.Structure):
    _fields_=[("PerProcessUserTimeLimit",ctypes.c_int64),("PerJobUserTimeLimit",ctypes.c_int64),
              ("LimitFlags",w.DWORD),("MinimumWorkingSetSize",ctypes.c_size_t),
              ("MaximumWorkingSetSize",ctypes.c_size_t),("ActiveProcessLimit",w.DWORD),
              ("Affinity",ctypes.c_size_t),("PriorityClass",w.DWORD),("SchedulingClass",w.DWORD)]
class IO(ctypes.Structure):
    _fields_=[("a",ctypes.c_uint64)]*6
class EXT(ctypes.Structure):
    _fields_=[("BasicLimitInformation",BASIC),("IoInfo",IO),
              ("ProcessMemoryLimit",ctypes.c_size_t),("JobMemoryLimit",ctypes.c_size_t),
              ("PeakProcessMemoryUsed",ctypes.c_size_t),("PeakJobMemoryUsed",ctypes.c_size_t)]
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x2000
job = k.CreateJobObjectW(None, None)
e = EXT(); e.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
print("SetInformationJobObject ok =", bool(k.SetInformationJobObject(job, 9, ctypes.byref(e), ctypes.sizeof(e))))
print("AssignProcessToJobObject(self) ok =", bool(k.AssignProcessToJobObject(job, k.GetCurrentProcess())))
print("restrictive job installed: KILL_ON_JOB_CLOSE, NO breakaway allowed, NO silent breakaway")

py = sys.executable; script = os.path.join(HERE, "heartbeat.py")
def spawn(route, flags):
    log = open(os.path.join(HERE, f"spawn.{route}.out"), "w")
    try:
        p = subprocess.Popen([py, script, route], creationflags=flags, stdin=subprocess.DEVNULL,
                             stdout=log, stderr=subprocess.STDOUT, cwd=HERE, close_fds=True)
        print(f"{route}: SPAWN OK child_pid={p.pid} flags={hex(flags)}")
    except OSError as ex:
        print(f"{route}: SPAWN FAILED flags={hex(flags)} winerror={getattr(ex,'winerror',None)} literal_error={ex}")
spawn("R6BA", 0x01000000)            # CREATE_BREAKAWAY_FROM_JOB
spawn("R6BB", 0x00000008 | 0x200)    # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
print("r6b launcher exiting -> job handle closes -> non-broken-away children get killed")
