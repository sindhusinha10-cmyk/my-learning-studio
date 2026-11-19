import ctypes, ctypes.wintypes as w
k = ctypes.WinDLL("kernel32", use_last_error=True)
INJ = w.BOOL()
k.IsProcessInJob(k.GetCurrentProcess(), None, ctypes.byref(INJ))
print("current_shell_in_job =", bool(INJ.value))
h = k.OpenProcess(0x0400, False, 23084)  # QUERY_INFORMATION
inq = w.BOOL(); k.IsProcessInJob(h, None, ctypes.byref(inq))
print("R6_child_23084_in_job =", bool(inq.value))
# extended limit info struct
class BASIC(ctypes.Structure):
    _fields_=[("PerProcessUserTimeLimit",ctypes.c_int64),("PerJobUserTimeLimit",ctypes.c_int64),
              ("LimitFlags",w.DWORD),("MinimumWorkingSetSize",ctypes.c_size_t),
              ("MaximumWorkingSetSize",ctypes.c_size_t),("ActiveProcessLimit",w.DWORD),
              ("Affinity",ctypes.c_size_t),("PriorityClass",w.DWORD),("SchedulingClass",w.DWORD)]
class IO(ctypes.Structure):
    _fields_=[("ReadOperationCount",ctypes.c_uint64),("WriteOperationCount",ctypes.c_uint64),
              ("OtherOperationCount",ctypes.c_uint64),("ReadTransferCount",ctypes.c_uint64),
              ("WriteTransferCount",ctypes.c_uint64),("OtherTransferCount",ctypes.c_uint64)]
class EXT(ctypes.Structure):
    _fields_=[("BasicLimitInformation",BASIC),("IoInfo",IO),
              ("ProcessMemoryLimit",ctypes.c_size_t),("JobMemoryLimit",ctypes.c_size_t),
              ("PeakProcessMemoryUsed",ctypes.c_size_t),("PeakJobMemoryUsed",ctypes.c_size_t)]
e = EXT(); r = k.QueryInformationJobObject(None, 9, ctypes.byref(e), ctypes.sizeof(e), None)
print("query_ok =", bool(r), "err =", ctypes.get_last_error())
fl = e.BasicLimitInformation.LimitFlags
print("LimitFlags = 0x%x" % fl)
for name, bit in [("BREAKAWAY_OK",0x800),("SILENT_BREAKAWAY_OK",0x1000),
                  ("KILL_ON_JOB_CLOSE",0x2000),("DIE_ON_UNHANDLED_EXCEPTION",0x400),
                  ("ACTIVE_PROCESS",0x8)]:
    print(f"  {name} = {bool(fl & bit)}")
