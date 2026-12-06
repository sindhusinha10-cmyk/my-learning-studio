# Duck.ai image generation and download with pywin32

Verified once end to end on 2026-12-06 on this Windows host: one prompt was submitted to the
DuckDuckGo Duck.ai image tool, the rendered image was saved to disk, and the saved file was
opened and confirmed as a real image.

Artifacts:

- Script: `tools/duck_ai_image.py`
- Sample output: `work/duck-ai-image/sample-printing-press-workshop.jpg` (1312 x 1199, JPEG)
- Run copy: `runtime/duck-images/printing-press-workshop.jpg` (runtime is gitignored)

## What the app is

The DuckDuckGo desktop app is an Electron style window whose class starts with
`HwndWrapper[DuckDuckGo`. It exposes Duck.ai with a Tools menu containing `Web Search`
and `Create Image`. There is no local API for the image tool, so the only automation
surface is the Win32 UI and the native save dialog.

## Steps that worked

1. Find the window with `win32gui.EnumWindows`, matching the window class prefix
   `HwndWrapper[DuckDuckGo` or a title starting with `DuckDuckGo`.
2. Call `shcore.SetProcessDpiAwareness(2)` before any coordinate work. Without it the
   mouse lands about 60 pixels off, which selected `Web Search` instead of `Create Image`.
3. Focus the window with `ShowWindow(SW_RESTORE)` and `SetForegroundWindow`.
4. Clear any active tool chip first. A previous click had left `Web Search` selected, and
   adding a second chip produced two tools at once.
5. Click `Tools` at window relative (295, 488), then click `Create Image` at (350, 428).
   The menu opens upward, so `Web Search` sits at about y=386 and `Create Image` at
   about y=428. Clicking y=422 hit `Web Search` in practice, which is how the offset
   was measured.
6. Click the composer at (400, 446), paste the prompt through the clipboard with
   `SetClipboardText` plus Ctrl+V, then send Enter with `keybd_event`.
7. First visit shows a Terms of Service gate with a `Continue` button at about (444, 436).
   That click accepts the site terms on the user's behalf, so it is a deliberate step and
   must be the owner's decision, not an incidental click.
8. Wait about 40 to 55 seconds. The tab title becomes the prompt text and a stop button
   appears while the image renders.
9. Right click the rendered image, then click `Save image as...` in the native menu.
   The menu positions used were (655, 232) for the item after opening the menu at
   image centre (576, 430).
10. The save dialog is class `#32770` with title `Save as`. Set the file name edit
    control, class `Edit` and control id 1001, to the full absolute target path, then
    send `BM_CLICK` to the `Button` with control id 1 (`&Save`).
11. Verify the file with PIL before claiming success.

## Measured facts and gotchas

- Duck.ai saved a JPEG even though the target path ended in `.png`. PIL reported
  `JPEG (1312, 1199) RGB`, and the image reader refused the mismatched extension.
  Always name the output `.jpg` or convert after reading the real format.
- `PrintWindow` with flag 2 does not capture the native context menu or hover overlays.
  Capture the real screen with `BitBlt` from `GetDesktopWindow` when menu geometry
  must be confirmed.
- Menu and composer coordinates are specific to the 1152 x 648 client window. Re-measure
  after resizing, zooming or a Duck.ai UI change.
- The generated image is an illustration, not evidence. For book use it still needs a
  rights decision and a provenance note, and it must not be presented as a historical
  photograph.

## Reproduce

```
python tools/duck_ai_image.py --prompt "An educational illustration of a 19th century Indian printing press workshop, workers setting type and pulling a proof sheet, flat editorial vector style, muted indigo and ochre palette, clean composition, no text" --out runtime/duck-images/printing-press-workshop.jpg
```

Then confirm the format:

```
python -c "from PIL import Image; im=Image.open('runtime/duck-images/printing-press-workshop.jpg'); print(im.format, im.size)"
```
