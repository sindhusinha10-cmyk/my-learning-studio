import sys, os, time, argparse
import win32gui, win32con, win32service, win32clipboard, win32process
import ctypes

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

def setup_desktop():
    try:
        hwinsta0 = win32service.OpenWindowStation("WinSta0", False, win32con.GENERIC_ALL)
        hwinsta0.SetProcessWindowStation()
        hdesk = win32service.OpenDesktop("default", 0, False, win32con.GENERIC_ALL)
        hdesk.SetThreadDesktop()
        return hdesk
    except Exception as e:
        return None

def click_and_paste(hwnd, text, send=False):
    setup_desktop()

    # Get window rect
    rect = win32gui.GetWindowRect(hwnd)
    left, top, right, bottom = rect
    width = right - left
    height = bottom - top

    # Set text to clipboard
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(text, win32clipboard.CF_UNICODETEXT)
    win32clipboard.CloseClipboard()

    cur_tid = kernel32.GetCurrentThreadId()
    target_tid, _ = win32process.GetWindowThreadProcessId(hwnd)

    user32.AttachThreadInput(cur_tid, target_tid, True)
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.BringWindowToTop(hwnd)
    win32gui.SetForegroundWindow(hwnd)
    win32gui.SetFocus(hwnd)
    user32.AttachThreadInput(cur_tid, target_tid, False)

    time.sleep(0.4)

    # In DeepAI Code and Kilo, the input textarea is at the bottom right/center.
    # We click at roughly bottom - 60px and center x to focus the editor
    target_x = left + int(width * 0.5)
    target_y = bottom - 70

    # Click the composer area
    user32.SetCursorPos(target_x, target_y)
    time.sleep(0.1)

    MOUSEEVENTF_LEFTDOWN = 0x0002
    MOUSEEVENTF_LEFTUP = 0x0004
    user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    time.sleep(0.05)
    user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
    time.sleep(0.3)

    # Send Ctrl+V
    VK_CONTROL = 0x11
    KEY_V = 0x56
    KEYEVENTF_KEYUP = 0x0002

    user32.keybd_event(VK_CONTROL, 0, 0, 0)
    user32.keybd_event(KEY_V, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(KEY_V, 0, KEYEVENTF_KEYUP, 0)
    user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

    if send:
        time.sleep(0.3)
        VK_RETURN = 0x0D
        user32.keybd_event(VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        user32.keybd_event(VK_RETURN, 0, KEYEVENTF_KEYUP, 0)

print("Helper click_and_paste defined.")
