"""Generate one image with DuckDuckGo Duck.ai and save it, using pywin32 only.

Why this exists: the DuckDuckGo desktop app has no public API for its image
tool, so the only automation surface is the Windows UI. Every step below is the
one observed to work on 2026-12-06 with the app window at 1152x648 client size.
Coordinates are window relative and must be re-measured after a layout change.

Usage:
    python tools/duck_ai_image.py --prompt "..." --out runtime/duck-images/name.jpg
"""

from __future__ import annotations

import argparse
import ctypes
import pathlib
import sys
import time

import win32api
import win32clipboard
import win32con
import win32gui
import win32ui

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

WINDOW_TITLE_HINT = 'DuckDuckGo'


def find_window() -> int:
    found = []

    def cb(hwnd, _):
        if not win32gui.IsWindowVisible(hwnd):
            return
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        if cls.startswith('HwndWrapper[DuckDuckGo') or title.startswith('DuckDuckGo'):
            found.append((hwnd, title))

    win32gui.EnumWindows(cb, None)
    if not found:
        raise SystemExit('DuckDuckGo window not found; open the app first')
    return found[0][0]


def focus(hwnd: int) -> None:
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    try:
        win32gui.SetForegroundWindow(hwnd)
    except Exception:
        pass
    time.sleep(0.4)


def click(hwnd: int, x: int, y: int, button: str = 'left') -> None:
    left, top, _, _ = win32gui.GetWindowRect(hwnd)
    win32api.SetCursorPos((left + x, top + y))
    time.sleep(0.15)
    down = win32con.MOUSEEVENTF_LEFTDOWN if button == 'left' else win32con.MOUSEEVENTF_RIGHTDOWN
    up = win32con.MOUSEEVENTF_LEFTUP if button == 'left' else win32con.MOUSEEVENTF_RIGHTUP
    win32api.mouse_event(down, 0, 0, 0, 0)
    time.sleep(0.08)
    win32api.mouse_event(up, 0, 0, 0, 0)
    time.sleep(0.4)


def paste_text(text: str) -> None:
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(text, win32clipboard.CF_UNICODETEXT)
    win32clipboard.CloseClipboard()
    time.sleep(0.3)
    win32api.keybd_event(0x11, 0, 0, 0)
    win32api.keybd_event(0x56, 0, 0, 0)
    win32api.keybd_event(0x56, 0, win32con.KEYEVENTF_KEYUP, 0)
    win32api.keybd_event(0x11, 0, win32con.KEYEVENTF_KEYUP, 0)
    time.sleep(0.6)


def press_enter() -> None:
    win32api.keybd_event(0x0D, 0, 0, 0)
    win32api.keybd_event(0x0D, 0, win32con.KEYEVENTF_KEYUP, 0)


def selection_chip_clear(hwnd: int) -> None:
    """Remove any active tool chip so the next selection is not doubled."""
    click(hwnd, 429, 488)


def open_tools(hwnd: int) -> None:
    click(hwnd, 295, 488)
    time.sleep(0.8)


def choose_create_image(hwnd: int) -> None:
    # Menu opens upward from the Tools button; Create Image is the second row.
    click(hwnd, 350, 428)
    time.sleep(0.8)


def save_as_dialog(timeout: float = 8.0) -> int:
    deadline = time.time() + timeout
    while time.time() < deadline:
        found = []

        def cb(hwnd, _):
            if win32gui.IsWindowVisible(hwnd) and win32gui.GetClassName(hwnd) == '#32770':
                title = win32gui.GetWindowText(hwnd)
                if 'Save' in title:
                    found.append(hwnd)

        win32gui.EnumWindows(cb, None)
        if found:
            return found[0]
        time.sleep(0.3)
    raise SystemExit('Save as dialog did not appear')


def write_save_path(dialog: int, target: pathlib.Path) -> None:
    edit = None
    button = None

    def cb(hwnd, _):
        nonlocal edit, button
        cls = win32gui.GetClassName(hwnd)
        cid = win32gui.GetDlgCtrlID(hwnd)
        if cls == 'Edit' and cid == 1001:
            edit = hwnd
        if cls == 'Button' and cid == 1:
            button = hwnd

    win32gui.EnumChildWindows(dialog, cb, None)
    if not edit or not button:
        raise SystemExit('Save dialog controls not found')
    win32gui.SetForegroundWindow(dialog)
    time.sleep(0.3)
    win32gui.SendMessage(edit, win32con.WM_SETTEXT, 0, str(target))
    time.sleep(0.5)
    win32gui.SendMessage(button, win32con.BM_CLICK, 0, 0)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--prompt', required=True)
    parser.add_argument('--out', required=True)
    parser.add_argument('--wait', type=float, default=45.0, help='seconds to wait for render')
    args = parser.parse_args()

    target = pathlib.Path(args.out).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)

    hwnd = find_window()
    focus(hwnd)
    selection_chip_clear(hwnd)
    open_tools(hwnd)
    choose_create_image(hwnd)

    # Composer sits above the tool row in the Duck.ai conversation view.
    click(hwnd, 400, 446)
    paste_text(args.prompt)
    press_enter()
    print('prompt submitted; waiting', args.wait, 'seconds')
    time.sleep(args.wait)

    # Right click the rendered image and choose Save image as.
    click(hwnd, 576, 430, button='right')
    time.sleep(1.2)
    # Save image as is the sixth entry in the native context menu.
    click(hwnd, 655, 232)
    dialog = save_as_dialog()
    write_save_path(dialog, target)
    time.sleep(2.5)

    if not target.exists():
        print('save failed: file missing', file=sys.stderr)
        return 1
    print('saved', target, target.stat().st_size, 'bytes')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())