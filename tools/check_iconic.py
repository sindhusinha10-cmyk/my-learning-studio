import win32gui, win32con, time

# Let's inspect win32gui.IsIconic for both HWNDs
for h in [131318, 2294368]:
    is_iconic = win32gui.IsIconic(h)
    rect = win32gui.GetWindowRect(h)
    print(f"HWND {h}: iconic={is_iconic}, rect={rect}")
