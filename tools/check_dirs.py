import os, json

deepai_config_dir = os.path.expandvars(r"%APPDATA%\deepai-code-desktop")
print("DeepAI AppData Dir:", deepai_config_dir, "Exists:", os.path.exists(deepai_config_dir))

kilo_config_dir = os.path.expandvars(r"%APPDATA%\KiloDesktop")
print("Kilo AppData Dir:", kilo_config_dir, "Exists:", os.path.exists(kilo_config_dir))

# Check Antigravity Kilo extension directory
antigravity_kilo_bin = r"c:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe"
print("Antigravity Kilo CLI Exists:", os.path.exists(antigravity_kilo_bin))
