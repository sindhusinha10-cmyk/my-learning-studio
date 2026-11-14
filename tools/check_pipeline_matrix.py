import json

with open('subjects/polity/app.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('CHAPTER_PIPELINE_STATUS = {')
idx2 = text.find('\n}\n', idx)
pipeline_str = text[idx:idx2+3]
print("Total length of pipeline status string:", len(pipeline_str))

# Find PIPELINE_PHASES or similar
idx_p = text.find('PIPELINE_PHASES = [')
if idx_p != -1:
    idx_p2 = text.find('\n]\n', idx_p)
    print("Pipeline phases:\n", text[idx_p:idx_p2+3])
else:
    print("PIPELINE_PHASES not named exactly like that")
