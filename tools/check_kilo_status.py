import win32gui, win32service, win32con

hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
hwinsta0.SetProcessWindowStation()
hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)

print("All active windows currently on desktop:")
def cb(hwnd, extra):
    if win32gui.IsWindow(hwnd) and win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        rect = win32gui.GetWindowRect(hwnd)
        w = rect[2] - rect[0]
        h = rect[3] - rect[1]
        if w > 200 and h > 200:
            print(f"HWND: {hwnd} | Rect: {rect} | Title: '{title}'")
win32gui.EnumDesktopWindows(hdesk, cb, None)
