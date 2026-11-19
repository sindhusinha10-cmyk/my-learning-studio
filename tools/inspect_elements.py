import win32service, win32gui, win32con
import uiautomation as auto

hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
hwinsta0.SetProcessWindowStation()
hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)

# Let's inspect the active DeepAI Code window (Rect: 125, 0, 1806, 1137)
hwnd = 984850
ctrl = auto.ControlFromHandle(hwnd)
print("Scanning controls inside DeepAI Code (HWND 984850)...")

# Walk through children
for c, depth in auto.WalkControl(ctrl, maxDepth=8):
    name = c.Name
    ctrl_type = c.ControlTypeName
    auto_id = c.AutomationId
    cls = c.ClassName
    if any(k in (name or '').lower() for k in ['do something', 'new chat', 'send', 'submit', 'aniket', 'deepai']) or ctrl_type in ['EditControl', 'ButtonControl']:
        print(f"Depth {depth}: Type={ctrl_type}, Name='{name}', AutoId='{auto_id}', Class='{cls}'")
