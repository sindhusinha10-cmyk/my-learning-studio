with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    s1 = f.read()

target1 = '<a href="/polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html"'
link1 = """<a href="/subjects/polity/composite-visuals.html" target="_blank" style="color: #6d28d9; font-weight: 700; text-decoration: none; background: #f5f3ff; padding: 0.3rem 0.5rem; border-radius: 4px; border: 1px solid #ddd6fe;">
          &bull; Master Annotated Visual Studio (10 Plates) &rarr;
        </a>\n        """

if link1.strip() not in s1:
    s1 = s1.replace(target1, link1 + target1)
    with open('subjects/polity/blueprint-studio.html', 'w', encoding='utf-8') as f:
        f.write(s1)
    print("Added composite-visuals link to blueprint-studio.html.")

with open('polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html', 'r', encoding='utf-8') as f:
    s2 = f.read()

target2 = '<a href="/subjects/polity/blueprint-studio.html"'
link2 = """<a href="/subjects/polity/composite-visuals.html" target="_blank" style="background: #7c3aed; color: #ffffff; padding: 0.5rem 1rem; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
      &#128444;&#65039; Annotated Visual Studio (10 Plates) &rarr;
    </a>\n    """

if link2.strip() not in s2:
    s2 = s2.replace(target2, link2 + target2)
    with open('polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html', 'w', encoding='utf-8') as f:
        f.write(s2)
    print("Added composite-visuals link to POLITY-MASTER-BLUEPRINT-STUDIO.html.")

