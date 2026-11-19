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
        print(f"Warning: could not bind WinSta0/default desktop: {e}")
        return None

def get_desktop_windows():
    hdesk = setup_desktop()
    windows = []
    def cb(hwnd, extra):
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        rect = win32gui.GetWindowRect(hwnd)
        w = rect[2] - rect[0]
        h = rect[3] - rect[1]
        if w > 200 and h > 200:
            if title in ["DeepAI Code", "Kilo"] or "DeepSeek" in title:
                tag = "deepai" if "DeepAI" in title else ("kilo" if "Kilo" in title else "deepseek")
                windows.append({
                    "hwnd": hwnd,
                    "title": title,
                    "class": cls,
                    "rect": rect,
                    "tag": tag
                })
    win32gui.EnumDesktopWindows(hdesk, cb, None)
    return windows

def list_targets():
    return get_desktop_windows()

def set_focus_and_paste(hwnd, text, send=False):
    # Copy text to Windows clipboard
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(text, win32clipboard.CF_UNICODETEXT)
    win32clipboard.CloseClipboard()

    cur_tid = kernel32.GetCurrentThreadId()
    target_tid, _ = win32process.GetWindowThreadProcessId(hwnd)

    user32.AttachThreadInput(cur_tid, target_tid, True)
    user32.ShowWindow(hwnd, win32con.SW_RESTORE)
    user32.BringWindowToTop(hwnd)
    user32.SetForegroundWindow(hwnd)
    user32.SetFocus(hwnd)
    user32.AttachThreadInput(cur_tid, target_tid, False)

    time.sleep(0.3)

    # Post Ctrl+V to window
    VK_CONTROL = 0x11
    KEY_V = 0x56
    KEYEVENTF_KEYUP = 0x0002

    user32.keybd_event(VK_CONTROL, 0, 0, 0)
    user32.keybd_event(KEY_V, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(KEY_V, 0, KEYEVENTF_KEYUP, 0)
    user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

    if send:
        time.sleep(0.1)
        VK_RETURN = 0x0D
        user32.keybd_event(VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        user32.keybd_event(VK_RETURN, 0, KEYEVENTF_KEYUP, 0)

def main():
    parser = argparse.ArgumentParser(description="Deterministic chat_message pilot for Kilo/DeepAI")
    sub = parser.add_subparsers(dest="cmd")
    
    sub.add_parser("list-targets")
    
    draft_p = sub.add_parser("draft")
    draft_p.add_argument("--target", required=True, choices=["deepai", "kilo", "deepseek"])
    draft_p.add_argument("--message", help="Message text")
    draft_p.add_argument("--message-file", help="Path to text file containing message")
    
    send_p = sub.add_parser("send")
    send_p.add_argument("--target", required=True, choices=["deepai", "kilo", "deepseek"])
    send_p.add_argument("--message", help="Message text")
    send_p.add_argument("--message-file", help="Path to text file containing message")
    send_p.add_argument("--delivery-id", required=True, help="Unique delivery ID")
    send_p.add_argument("--send", action="store_true", help="Explicitly send (hit Enter)")

    args = parser.parse_args()

    if args.cmd == "list-targets":
        targets = list_targets()
        print(f"Discovered {len(targets)} active chat targets on desktop:")
        for idx, t in enumerate(targets):
            print(f"[{idx}] HWND: {t['hwnd']} | Target: {t['tag']} | Title: '{t['title']}' | Rect: {t['rect']}")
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
        matched = [t for t in targets if t["tag"] == args.target]
        if not matched:
            print(f"Error: Target '{args.target}' window not found.")
            sys.exit(1)

        target = matched[0]
        hwnd = target["hwnd"]
        print(f"Binding to Target: {target['tag']} (HWND {hwnd}, Title: '{target['title']}')")

        is_send = (args.cmd == "send" and args.send)
        set_focus_and_paste(hwnd, msg, send=is_send)

        if not is_send:
            print(f"DRAFTED: Successfully pasted message into {target['tag']} composer (HWND {hwnd}) without submitting.")
        else:
            print(f"SUBMITTED: Message submitted with delivery-id {args.delivery_id} to {target['tag']} (HWND {hwnd}).")

if __name__ == "__main__":
    main()
