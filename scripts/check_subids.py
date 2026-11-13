with open("polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html", "r", encoding="utf-8") as f:
    text = f.read()

idx = text.find("const subIds =")
if idx != -1:
    print(text[idx:idx+800])
else:
    print("const subIds not found")

