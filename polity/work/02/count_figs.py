import re
from bs4 import BeautifulSoup

with open("01-historical-background.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

figures = soup.find_all("figure")
print(f"Total figures in 01: {len(figures)}")
for fig in figures[:8]:
    fig_id = fig.get("id", "no-id")
    fig_class = fig.get("class", [])
    caption = fig.find("figcaption")
    cap_text = caption.get_text(strip=True)[:60] if caption else "No caption"
    print(f"  [{fig_id}] ({' '.join(fig_class)}): {cap_text}")
