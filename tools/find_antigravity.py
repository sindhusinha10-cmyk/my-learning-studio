import os, glob

base = os.path.expandvars(r"%LOCALAPPDATA%\Programs")
if os.path.exists(base):
    for d in os.listdir(base):
        print("Program in Local/Programs:", d)
