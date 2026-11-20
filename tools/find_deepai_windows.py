import win32gui

def enum_windows_callback(hwnd, extra):
    title = win32gui.GetWindowText(hwnd)
    cls = win32gui.GetClassName(hwnd)
    if title:
        for needle in ["DeepAI", "deepai", "Claude", "Antigravity", "avd", "Chrome"]:
            if needle.lower() in title.lower():
                vis = win32gui.IsWindowVisible(hwnd)
                rect = win32gui.GetWindowRect(hwnd)
                print(f"HWND: {hwnd} | Vis: {vis} | Class: {cls} | Title: {repr(title)} | Rect: {rect}")
                break

win32gui.EnumWindows(enum_windows_callback, None)
