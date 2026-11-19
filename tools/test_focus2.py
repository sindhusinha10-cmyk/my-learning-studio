import win32gui, win32con, win32service, win32process
import ctypes

user32 = ctypes.windll.user32

hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
hwinsta0.SetProcessWindowStation()
hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)
hdesk.SetThreadDesktop()

hwnd = 984850
cur_thread_id = ctypes.windll.kernel32.GetCurrentThreadId()
target_thread_id, _ = win32process.GetWindowThreadProcessId(hwnd)

print(f"Current Thread: {cur_thread_id}, Target Thread: {target_thread_id}")
user32.AttachThreadInput(cur_thread_id, target_thread_id, True)
user32.ShowWindow(hwnd, win32con.SW_RESTORE)
res = user32.SetForegroundWindow(hwnd)
user32.BringWindowToTop(hwnd)
user32.AttachThreadInput(cur_thread_id, target_thread_id, False)

print("Forced focus result:", res)
