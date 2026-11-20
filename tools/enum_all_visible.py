import win32gui, win32process

def enum_windows():
    results = []
    def cb(hwnd, extra):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title:
                _, pid = win32process.GetWindowThreadProcessId(hwnd)
                rect = win32gui.GetWindowRect(hwnd)
                results.append((hwnd, pid, title, rect))
    win32gui.EnumWindows(cb, None)
    return results

for h, pid, t, r in enum_windows():
    if "DeepAI" in t or "Kilo" in t or "Antigravity" in t:
        print(f"HWND: {h} | PID: {pid} | Rect: {r} | Title: {t}")
