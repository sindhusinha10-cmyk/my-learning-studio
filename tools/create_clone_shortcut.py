import win32com.client
import os

desktop = os.path.expandvars(r'%USERPROFILE%\Desktop')
shortcut_path = os.path.join(desktop, 'DeepAI Code (Clone 01).lnk')

shell = win32com.client.Dispatch('WScript.Shell')
sc = shell.CreateShortCut(shortcut_path)
sc.TargetPath = r'C:\Windows\System32\cmd.exe'
sc.Arguments = '/c set "T3CODE_HOME=C:\\Users\\AkshatSinha\\.deepai-code-clone01" && set "APPDATA=C:\\Users\\AkshatSinha\\.deepai-code-clone01\\roaming" && start "" "C:\\Users\\AkshatSinha\\AppData\\Local\\Programs\\deepai-code-desktop\\DeepAI Code.exe" "C:\\Users\\AkshatSinha\\Documents\\avd\\mppsc avd"'
sc.IconLocation = r'C:\Users\AkshatSinha\AppData\Local\Programs\deepai-code-desktop\DeepAI Code.exe,0'
sc.WorkingDirectory = r'C:\Users\AkshatSinha\Documents\avd\mppsc avd'
sc.WindowStyle = 7
sc.Save()
print('SUCCESS: Created shortcut at', shortcut_path)
