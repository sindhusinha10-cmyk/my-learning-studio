import win32gui, win32process, subprocess

# PID 5936 -> Aniket clone01
# PID 17884 -> Mak primary

def get_child_windows(parent_pid):
    windows = []
    def cb(hwnd, extra):
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        if pid == parent_pid:
            title = win32gui.GetWindowText(hwnd)
            cls = win32gui.GetClassName(hwnd)
            rect = win32gui.GetWindowRect(hwnd)
            vis = win32gui.IsWindowVisible(hwnd)
            windows.append((hwnd, vis, rect, cls, title))
    win32gui.EnumWindows(cb, None)
    return windows

print("=== Aniket (PID 5936) ===")
for w in get_child_windows(5936):
    print(w)

print("\n=== Mak (PID 17884) ===")
for w in get_child_windows(17884):
    print(w)
