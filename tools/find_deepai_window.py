import uiautomation as auto

deepai_procs = [14740, 24636, 2856, 22684, 22424, 14892, 17336, 23092, 27436, 26192, 8980, 20448, 26696, 10772, 18512]
found = []
for pid in deepai_procs:
    window = auto.WindowControl(ProcessId=pid)
    if window.Exists(maxSearchSeconds=0.2):
        print(f"Found DeepAI window for PID {pid}: Title='{window.Name}', Class='{window.ClassName}'")
        found.append(window)

if not found:
    print("Checking root children search...")
    for control, depth in auto.WalkControl(auto.GetRootControl(), maxDepth=2):
        if any(x in control.Name.lower() for x in ['deepai', 'deepseek', 'mppsc', 'do something']):
            print(f"Found control: Depth={depth}, Type={control.ControlTypeName}, Name='{control.Name}', PID={control.ProcessId}")
