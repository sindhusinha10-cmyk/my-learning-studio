import os

plates = [
    ("Plate 01", "polity/assets/img/01-p04-buxar.webp"),
    ("Plate 02", "polity/assets/img/01-i9-treaty-allahabad.webp"),
    ("Plate 03", "polity/assets/img/01-p02-cossijurah.webp"),
    ("Plate 04", "polity/assets/img/01-p01-tilka-manjhi.webp"),
    ("Plate 05", "polity/assets/img/01-i8-jabalpur-flag.webp"),
    ("Plate 06", "polity/assets/img/01-i7-poona-pact.webp"),
    ("Plate 07", "polity/assets/img/01-p03-assembly-first-sitting.webp"),
    ("Plate 08", "polity/assets/img/Leaders_adopting_the_objectives_…_20261026014432.jpg"),
    ("Plate 09", "polity/assets/img/Ambedkar_addressing_assembly_20261026014432.jpg"),
    ("Plate 10", "polity/assets/img/Artists_illustrating_manuscript_…_20261026014432.jpg"),
]

for name, path in plates:
    exists = os.path.exists(path)
    print(f"{name}: {path} -> Exists: {exists}")
    if not exists:
        # search for similar
        basename = os.path.basename(path).split('_')[0]
        matches = [f for f in os.listdir('polity/assets/img') if basename in f]
        print(f"   Matches: {matches}")

