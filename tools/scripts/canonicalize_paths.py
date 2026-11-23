import io

path = 'economy/research/RESOURCE-MANIFEST-01.tsv'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Count backslashes before
bs_before = content.count('\\')

# Replace all backslashes with forward slashes
content = content.replace('\\', '/')

bs_after = content.count('\\')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'Backslashes before: {bs_before}')
print(f'Backslashes after: {bs_after}')
print('All file_path separators canonicalised to forward slash.')
print()

# Show first few lines to verify
lines = content.split('\n')
for i, line in enumerate(lines[:5]):
    print(f'Line {i+1}: {line[:120]}')
