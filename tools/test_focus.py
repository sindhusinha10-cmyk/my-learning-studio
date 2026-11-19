import win32gui, win32con, win32service
import ctypes

user32 = ctypes.windll.user32

hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
hwinsta0.SetProcessWindowStation()
hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)
hdesk.SetThreadDesktop()

hwnd = 984850
print("Testing SetForegroundWindow with SetThreadDesktop on HWND", hwnd)
res = user32.SetForegroundWindow(hwnd)
print("SetForegroundWindow result:", res)
