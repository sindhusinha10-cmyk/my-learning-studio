import os

img_01 = os.listdir('image repo/01 chapter')
img_02 = os.listdir('image repo/02 chapter')
assets = os.listdir('polity/assets/img')

print(f"Images in 'image repo/01 chapter': {len(img_01)}")
print(f"Images in 'image repo/02 chapter': {len(img_02)}")
print(f"Images in 'polity/assets/img': {len(assets)}")

# Check if image repo files are copied to assets/img
print("\nSample files in image repo/01 chapter:")
for f in img_01[:8]:
    print("  -", f)

print("\nSample files in image repo/02 chapter:")
for f in img_02[:8]:
    print("  -", f)

