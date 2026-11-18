#!/usr/bin/env python3
"""Focus the Antigravity window and paste a lane prompt.

This helper is intentionally small. It does not find controls inside webviews,
does not press Enter by default, and does not approve commands. The operator
must click the correct lane input before the paste, or pass a stable --click
offset for the current window layout.

Requires pywin32. No network access.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

try:
    import win32api
    import win32clipboard
    import win32con
    import win32gui
except ImportError as exc:
    raise SystemExit("pywin32 is required: python -m pip install pywin32") from exc

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


DEFAULT_TITLE = "Antigravity"


def list_windows() -> int:
    rows: list[tuple[int, str]] = []

    def visit(hwnd: int, _extra: object) -> bool:
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title.strip():
                rows.append((hwnd, title))
        return True

    win32gui.EnumWindows(visit, None)
    for hwnd, title in rows:
        print(f"{hwnd}\t{title}")
    return 0


def find_window(title_part: str) -> int:
    matches: list[tuple[int, str]] = []

    def visit(hwnd: int, _extra: object) -> bool:
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title_part.lower() in title.lower():
                matches.append((hwnd, title))
        return True

    win32gui.EnumWindows(visit, None)
    if not matches:
        raise SystemExit(f"No visible window contains: {title_part}")
    if len(matches) > 1:
        print("Multiple windows match. Choose a narrower --title:")
        for hwnd, title in matches:
            print(f"  {hwnd}\t{title}")
    return matches[0][0]


def set_clipboard(text: str) -> None:
    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardData(win32con.CF_UNICODETEXT, text)
    finally:
        win32clipboard.CloseClipboard()


def focus_window(hwnd: int) -> None:
    if win32gui.IsIconic(hwnd):
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.BringWindowToTop(hwnd)
    try:
        win32gui.SetForegroundWindow(hwnd)
    except Exception:
        # Windows can refuse foreground changes. An Alt tap often releases it.
        win32api.keybd_event(win32con.VK_MENU, 0, 0, 0)
        win32api.keybd_event(win32con.VK_MENU, 0, win32con.KEYEVENTF_KEYUP, 0)
        win32gui.SetForegroundWindow(hwnd)


def click_relative(hwnd: int, x: int, y: int) -> None:
    left, top, _right, _bottom = win32gui.GetWindowRect(hwnd)
    win32api.SetCursorPos((left + x, top + y))
    time.sleep(0.2)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)


def send_ctrl_v() -> None:
    win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
    win32api.keybd_event(ord("V"), 0, 0, 0)
    time.sleep(0.1)
    win32api.keybd_event(ord("V"), 0, win32con.KEYEVENTF_KEYUP, 0)
    win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)


def send_enter() -> None:
    win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)
    win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)


def read_prompt(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"Prompt file not found: {path}")
    text = path.read_text(encoding="utf-8")
    em = text.count(chr(0x2014))
    en = text.count(chr(0x2013))
    if em or en:
        raise SystemExit(f"Prompt contains dashes: em={em} en={en}. Fix it first.")
    if not text.strip():
        raise SystemExit("Prompt is empty.")
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Paste a lane prompt into Antigravity.")
    parser.add_argument("--list-windows", action="store_true", help="List visible window titles.")
    parser.add_argument("--title", default=DEFAULT_TITLE, help="Window title substring.")
    parser.add_argument("--lane", default="manual", help="Lane label for the log line.")
    parser.add_argument("--prompt", type=Path, help="Prompt file to paste.")
    parser.add_argument("--wait", type=float, default=5.0, help="Seconds after focus before paste.")
    parser.add_argument("--click", nargs=2, type=int, metavar=("X", "Y"), help="Click offset inside the window.")
    parser.add_argument("--send", action="store_true", help="Press Enter after paste. Off by default.")
    parser.add_argument("--dry-run", action="store_true", help="Read and validate only.")
    args = parser.parse_args()

    if args.list_windows:
        return list_windows()

    if not args.prompt:
        parser.error("--prompt is required unless --list-windows is used")

    text = read_prompt(args.prompt)
    print(f"lane={args.lane} prompt={args.prompt} chars={len(text)}")
    if args.dry_run:
        print("dry_run=1 no window touched")
        return 0

    hwnd = find_window(args.title)
    print(f"window={hwnd} title={win32gui.GetWindowText(hwnd)!r}")

    focus_window(hwnd)
    time.sleep(0.5)

    if args.click:
        click_relative(hwnd, args.click[0], args.click[1])
        print(f"clicked offset=({args.click[0]},{args.click[1]})")

    set_clipboard(text)
    print(f"clipboard_chars={len(text)}")
    print(f"click the {args.lane} input now; pasting in {args.wait:.0f}s")
    time.sleep(max(args.wait, 0))

    focus_window(hwnd)
    send_ctrl_v()
    print("pasted=1")

    if args.send:
        time.sleep(0.5)
        send_enter()
        print("enter=1")

    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
