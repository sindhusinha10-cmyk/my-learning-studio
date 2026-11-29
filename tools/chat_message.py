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

def get_desktop_windows():
    hdesk = setup_desktop()
    windows = []
    def cb(hwnd, extra):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            cls = win32gui.GetClassName(hwnd)
            rect = win32gui.GetWindowRect(hwnd)
            w = rect[2] - rect[0]
            h = rect[3] - rect[1]
            # Minimized windows on Windows report negative off-screen coordinates or small rects
            if (w > 200 and h > 200) or win32gui.IsIconic(hwnd) or "DeepAI" in title or "Kilo" in title:
                if title in ["DeepAI Code", "Kilo"] or "Antigravity" in title or "Claude" in title:
                    tag = "deepai" if "DeepAI" in title else ("kilo" if "Kilo" in title else ("antigravity" if "Antigravity" in title else "claude"))
                    role = ""
                    if tag == "deepai":
                        _, pid = win32process.GetWindowThreadProcessId(hwnd)
                        if pid == 23092:
                            role = "aniket"
                        elif pid == 14740:
                            role = "mak"
                    windows.append({
                        "hwnd": hwnd,
                        "title": title,
                        "class": cls,
                        "rect": rect,
                        "tag": tag,
                        "role": role
                    })
    win32gui.EnumDesktopWindows(hdesk, cb, None)
    return windows

def list_targets():
    return get_desktop_windows()

def paste_to_window(hwnd, text, send=False):
    # Set text to clipboard
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(text, win32clipboard.CF_UNICODETEXT)
    win32clipboard.CloseClipboard()

    cur_tid = kernel32.GetCurrentThreadId()
    target_tid, _ = win32process.GetWindowThreadProcessId(hwnd)

    user32.AttachThreadInput(cur_tid, target_tid, True)
    user32.ShowWindow(hwnd, win32con.SW_RESTORE)
    user32.BringWindowToTop(hwnd)
    # Tap Alt briefly so Windows allows SetForegroundWindow reliably
    user32.keybd_event(0x12, 0, 0, 0)
    user32.keybd_event(0x12, 0, 0x0002, 0)
    try:
        user32.SetForegroundWindow(hwnd)
    except:
        pass
    try:
        user32.SetFocus(hwnd)
    except:
        pass
    user32.AttachThreadInput(cur_tid, target_tid, False)
    fg = user32.GetForegroundWindow()
    print(f"Foreground check: target={hwnd}, active={fg}, match={fg == hwnd}")

    time.sleep(0.5)

    # Read rect after SW_RESTORE so minimized windows report true coordinates
    rect = win32gui.GetWindowRect(hwnd)
    left, top, right, bottom = rect
    width = right - left
    height = bottom - top

    # In DeepAI Code and Kilo:
    # Top-level window rect (e.g. left=83, top=0, right=1204, bottom=758)
    # The composer is in the right pane bottom center.
    # The left sidebar is roughly 250px.
    # Main chat pane runs from left+250 to right.
    # So the composer center is left + 250 + (width - 250)*0.5 = left + width*0.6
    # Composer height is around bottom - 60px.
    title = win32gui.GetWindowText(hwnd)
    if "DeepAI" in title:
        target_x = left + int(width * 0.55)
        target_y = bottom - 130
    elif "Kilo" in title:
        target_x = left + int(width * 0.38)
        target_y = bottom - 115
    else:
        target_x = left + int(width * 0.55)
        target_y = bottom - 65

    # Move cursor and click twice to firmly focus the editor
    user32.SetCursorPos(target_x, target_y)
    time.sleep(0.1)

    MOUSEEVENTF_LEFTDOWN = 0x0002
    MOUSEEVENTF_LEFTUP = 0x0004
    for _ in range(2):
        user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(0.1)

    time.sleep(0.2)

    # Paste via Ctrl+V
    VK_CONTROL = 0x11
    KEY_V = 0x56
    KEYEVENTF_KEYUP = 0x0002

    user32.keybd_event(VK_CONTROL, 0, 0, 0)
    user32.keybd_event(KEY_V, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(KEY_V, 0, KEYEVENTF_KEYUP, 0)
    user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

    if send:
        time.sleep(0.4)
        VK_RETURN = 0x0D
        user32.keybd_event(VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        user32.keybd_event(VK_RETURN, 0, KEYEVENTF_KEYUP, 0)

    # Return window to minimized/background state so it never stays in the user's face
    time.sleep(0.3)
    user32.ShowWindow(hwnd, win32con.SW_MINIMIZE)

def main():
    parser = argparse.ArgumentParser(description="Deterministic chat_message pilot for Kilo/DeepAI")
    sub = parser.add_subparsers(dest="cmd")
    
    sub.add_parser("list-targets")
    
    draft_p = sub.add_parser("draft", help="Paste message into composer without pressing Enter")
    draft_p.add_argument("--target", default="deepai", choices=["deepai", "aniket", "mak", "kilo", "antigravity", "all"])
    draft_p.add_argument("--hwnd", type=int, help="Specific window HWND")
    draft_p.add_argument("--message", help="Message text")
    draft_p.add_argument("--message-file", help="Path to text file containing message")
    draft_p.add_argument("--delivery-id", help="Optional delivery ID")
    draft_p.add_argument("--send", action="store_true", help="Also send/submit with Enter")
    
    send_p = sub.add_parser("send", help="Paste message and submit with Enter")
    send_p.add_argument("--target", default="deepai", choices=["deepai", "aniket", "mak", "kilo", "antigravity", "all"])
    send_p.add_argument("--hwnd", type=int, help="Specific window HWND")
    send_p.add_argument("--message", help="Message text")
    send_p.add_argument("--message-file", help="Path to text file containing message")
    send_p.add_argument("--delivery-id", default="MANUAL-SEND", help="Delivery tracking ID")
    send_p.add_argument("--send", action="store_true", default=True, help="Explicitly send (hit Enter, default True in send mode)")
    send_p.add_argument("--no-send", action="store_false", dest="send", help="Draft only without hitting Enter")

    args = parser.parse_args()

    if args.cmd == "list-targets":
        targets = list_targets()
        print(f"Discovered {len(targets)} active chat targets on desktop:")
        for idx, t in enumerate(targets):
            role_info = f" (Role: {t['role']})" if t.get('role') else ""
            print(f"[{idx}] HWND: {t['hwnd']} | Target: {t['tag']}{role_info} | Title: '{t['title']}' | Rect: {t['rect']}")
        return

    if args.cmd in ["draft", "send"]:
        msg = args.message
        if args.message_file:
            with open(args.message_file, "r", encoding="utf-8") as f:
                msg = f.read()
        if not msg:
            print("Error: No message content provided.")
            sys.exit(1)

        targets = list_targets()
        if args.hwnd:
            matched = [t for t in targets if t["hwnd"] == args.hwnd]
        elif args.target == "aniket":
            matched = [t for t in targets if t.get("role") == "aniket" or t["hwnd"] == 984850]
        elif args.target == "mak":
            matched = [t for t in targets if t.get("role") == "mak" or t["hwnd"] == 6686676]
        elif args.target == "all":
            matched = targets
        else:
            matched = [t for t in targets if t["tag"] == args.target]

        if not matched:
            print(f"Error: Target '{args.target}' window not found.")
            sys.exit(1)

        is_send = (args.cmd == "send" and args.send)

        for target in matched:
            hwnd = target["hwnd"]
            print(f"Targeting: {target['tag']} (HWND {hwnd}, Title: '{target['title']}')")
            paste_to_window(hwnd, msg, send=is_send)
            if not is_send:
                print(f"DRAFTED: Successfully pasted message into {target['tag']} composer (HWND {hwnd}).")
            else:
                print(f"SUBMITTED: Message submitted with delivery-id {args.delivery_id} to {target['tag']} (HWND {hwnd}).")
            time.sleep(1.0)

if __name__ == "__main__":
    main()
