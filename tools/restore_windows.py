import win32gui, win32con, time

# Bring 131318 and 2294368 out of minimization
for h in [131318, 2294368]:
    win32gui.ShowWindow(h, win32con.SW_RESTORE)

time.sleep(1)

for h in [131318, 2294368]:
    rect = win32gui.GetWindowRect(h)
    print(f"HWND {h} rect after restore: {rect}")
