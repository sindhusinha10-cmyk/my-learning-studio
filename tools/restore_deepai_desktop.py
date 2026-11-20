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

setup_desktop()
for h in [131318, 2294368]:
    win32gui.ShowWindow(h, win32con.SW_RESTORE)
    print(f"Restored HWND {h}")
