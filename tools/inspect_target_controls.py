import traceback
try:
    import win32service, win32gui, win32con, win32process
    import uiautomation as auto

    hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
    hwinsta0.SetProcessWindowStation()
    hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)
    print("Desktop opened successfully")

    # Let's find current HWNDs for DeepAI Code and Kilo
    targets = []
    def cb(hwnd, extra):
        title = win32gui.GetWindowText(hwnd)
        if title in ['DeepAI Code', 'Kilo']:
            targets.append((hwnd, title))
    win32gui.EnumDesktopWindows(hdesk, cb, None)
    print("Found targets:", targets)

    for hwnd, title in targets:
        rect = win32gui.GetWindowRect(hwnd)
        vis = win32gui.IsWindowVisible(hwnd)
        print(f"HWND {hwnd} ({title}): Rect={rect}, Vis={vis}")
        ctrl = auto.ControlFromHandle(hwnd)
        print(f"  Control: Type={ctrl.ControlTypeName}, Name='{ctrl.Name}', Class='{ctrl.ClassName}'")
except Exception as e:
    traceback.print_exc()
