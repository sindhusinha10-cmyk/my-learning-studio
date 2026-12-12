import win32com.client
import os

desktop = os.path.expandvars(r'%USERPROFILE%\Desktop')
shortcut_path = os.path.join(desktop, 'Qoder (Clone 01).lnk')

shell = win32com.client.Dispatch('WScript.Shell')
sc = shell.CreateShortCut(shortcut_path)
sc.TargetPath = r'C:\Users\AkshatSinha\AppData\Local\Programs\Qoder\Qoder.exe'
sc.Arguments = '--user-data-dir="C:\\Users\\AkshatSinha\\.qoder-clone01" "C:\\Users\\AkshatSinha\\Documents\\avd\\mppsc avd"'
sc.IconLocation = r'C:\Users\AkshatSinha\AppData\Local\Programs\Qoder\Qoder.exe,0'
sc.WorkingDirectory = r'C:\Users\AkshatSinha\Documents\avd\mppsc avd'
sc.WindowStyle = 7
sc.Save()
print('SUCCESS: Created shortcut at', shortcut_path)
