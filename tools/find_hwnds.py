import win32gui, win32process

pids = {14740, 24636, 2856, 22684, 22424, 14892, 17336, 23092, 27436, 26192, 8980, 20448, 26696, 10772, 18512, 6776, 26044, 10624, 2948, 24880}

def enum_cb(hwnd, extra):
    tid, pid = win32process.GetWindowThreadProcessId(hwnd)
    if pid in pids:
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        rect = win32gui.GetWindowRect(hwnd)
        vis = win32gui.IsWindowVisible(hwnd)
        print(f"HWND: {hwnd} | PID: {pid} | Vis: {vis} | Rect: {rect} | Class: {cls} | Title: '{title}'")

win32gui.EnumWindows(enum_cb, None)
