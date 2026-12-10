import json
import json

# Read polity skeleton.json
with open(r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity\skeleton.json", 'r', encoding='utf-8') as f:
    skel = json.load(f)

print("skeleton.json type:", type(skel))
if isinstance(skel, dict):
    print("Keys:", list(skel.keys())[:20])
    for k in list(skel.keys())[:10]:
        v = skel[k]
        if isinstance(v, list):
            print(f"  {k}: list of {len(v)} items")
            if v:
                print(f"    first: {v[0]}")
        elif isinstance(v, dict):
            print(f"  {k}: dict with {len(v)} keys")
        else:
            print(f"  {k}: {type(v).__name__} = {v}")
elif isinstance(skel, list):
    print("Length:", len(skel))
    print("First 3 items:")
    for item in skel[:3]:
        print("  ", item)

print("\n" + "="*60 + "\n")

# Read polity toc.json
with open(r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity\toc.json", 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("toc.json type:", type(toc))
if isinstance(toc, dict):
    print("Keys:", list(toc.keys())[:20])
    for k in list(toc.keys())[:10]:
        v = toc[k]
        if isinstance(v, list):
            print(f"  {k}: list of {len(v)} items")
            if v:
                print(f"    first: {v[0]}")
        elif isinstance(v, dict):
            print(f"  {k}: dict with {len(v)} keys")
        else:
            print(f"  {k}: {type(v).__name__} = {v}")
elif isinstance(toc, list):
    print("Length:", len(toc))
    print("First 3 items:")
    for item in toc[:3]:
        print("  ", item)