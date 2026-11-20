import win32gui, win32process, win32service, win32con

def setup_desktop():
    try:
        hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
        hwinsta0.SetProcessWindowStation()
        hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)
        hdesk.SetThreadDesktop()
        return hdesk
    except Exception as e:
        return None

hdesk = setup_desktop()
pids = [5936, 17884]
def cb(hwnd, extra):
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    if pid in pids:
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        rect = win32gui.GetWindowRect(hwnd)
        vis = win32gui.IsWindowVisible(hwnd)
        print(f"HWND: {hwnd} | PID: {pid} | Vis: {vis} | Rect: {rect} | Cls: {cls} | Title: {repr(title)}")

win32gui.EnumDesktopWindows(hdesk, cb, None)
