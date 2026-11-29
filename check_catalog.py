import json
with open('mppsc new nov/runtime/step0/catalog.json') as f:
    catalog = json.load(f)

# Check specific economy book IDs
for bid in ['eebcfe27', '0adaf5fc', '3bacf603', '31a73544', '987d71c5', 'afc6babe', '42a8b782', 'b6cc48b8', 'f09e55e5', '728a823c', 'f0c78ea1', '3f817097', '04c7be00', 'bba7cfb6']:
    info = catalog.get(bid, {})
    title = info.get('title', 'UNKNOWN')
    path = info.get('relative_path', 'N/A')
    print(bid + ': title=' + title[:60] + ', path=' + path[:80])