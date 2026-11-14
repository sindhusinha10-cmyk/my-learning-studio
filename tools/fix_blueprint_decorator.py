"""
Fix decorator on blueprint_page
"""

with open("subjects/polity/app.py", "r", encoding="utf-8") as f:
    text = f.read()

# Remove any erroneous decoration on get_blueprint_client_js
text = text.replace(
    '@app.get("/blueprint", response_class=HTMLResponse)\ndef get_blueprint_client_js()',
    'def get_blueprint_client_js()'
)

# Ensure @app.get("/blueprint", response_class=HTMLResponse) is right before async def blueprint_page
if '@app.get("/blueprint", response_class=HTMLResponse)\nasync def blueprint_page' not in text:
    text = text.replace(
        'async def blueprint_page(',
        '@app.get("/blueprint", response_class=HTMLResponse)\nasync def blueprint_page('
    )

with open("subjects/polity/app.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Fixed route decoration for blueprint_page.")
