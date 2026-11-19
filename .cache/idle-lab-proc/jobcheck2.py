import ctypes, ctypes.wintypes as w, os
k = ctypes.WinDLL("kernel32", use_last_error=True)
k.IsProcessInJob.argtypes=[w.HANDLE,w.HANDLE,ctypes.POINTER(w.BOOL)]
k.QueryInformationJobObject.restype = w.BOOL
k.CloseHandle.argtypes=[w.HANDLE]
h = k.OpenProcess(0x1000, False, os.getpid())  # QUERY_LIMITED_INFORMATION
b = w.BOOL(); ok = k.IsProcessInJob(h, None, ctypes.byref(b))
print(f"shell_pid={os.getpid()} IsProcessInJob ok={bool(ok)} in_job={bool(b.value)} lasterr={ctypes.get_last_error()}")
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
e = EXT(); ctypes.memset(ctypes.byref(e), 0xAB, ctypes.sizeof(e))  # poison to detect no-write
n = w.DWORD(0)
r = k.QueryInformationJobObject(None, 9, ctypes.byref(e), ctypes.sizeof(e), ctypes.byref(n))
err = ctypes.get_last_error()
print(f"QueryInformationJobObject(NULL) ret={r} err={err} bytes_returned={n.value}")
print(f"LimitFlags=0x%x (0xABABABAB poison means it never wrote)" % e.BasicLimitInformation.LimitFlags)
