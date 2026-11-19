import win32service, win32gui, win32process, win32con

hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
hwinsta0.SetProcessWindowStation()

hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)
def desk_cb(hwnd, extra):
    title = win32gui.GetWindowText(hwnd)
    if title:
        tid, pid = win32process.GetWindowThreadProcessId(hwnd)
        print(f"HWND: {hwnd} | PID: {pid} | Title: '{title}'")

win32gui.EnumDesktopWindows(hdesk, desk_cb, None)
