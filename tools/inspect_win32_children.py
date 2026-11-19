import win32service, win32gui, win32con
import uiautomation as auto
import comtypes
comtypes.CoInitialize()

hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
hwinsta0.SetProcessWindowStation()
hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)

# Let's inspect child HWNDs using Win32 API directly
hwnd = 984850
children = []
def enum_child_cb(chwnd, extra):
    cls = win32gui.GetClassName(chwnd)
    title = win32gui.GetWindowText(chwnd)
    rect = win32gui.GetWindowRect(chwnd)
    children.append((chwnd, cls, title, rect))
win32gui.EnumChildWindows(hwnd, enum_child_cb, None)

print(f"Child HWNDs of {hwnd}: count={len(children)}")
for ch in children:
    print(f"  Child HWND: {ch[0]}, Class: '{ch[1]}', Title: '{ch[2]}', Rect: {ch[3]}")
