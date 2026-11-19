import win32service, win32gui

def winsta_cb(winsta_name):
    print(f"WindowStation: {winsta_name}")

stations = win32service.EnumWindowStations()
print("WindowStations:", stations)
