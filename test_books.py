import urllib.request
import json

r = urllib.request.urlopen('http://127.0.0.1:8000/api/v1/step0/books', timeout=5)
books = json.loads(r.read().decode())
print(f'Books: {len(books)}')
for b in books:
    print(f'  {b["id"]}: {b["title"]} ({b["subject"]})')
