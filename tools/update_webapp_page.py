path = 'webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# Update S6 status in 16
old_s6 = "{ num: 6, title: 'The Treaty and the Annexation (1843-1849)', words: 3300, status: 'draft', laneNote: 'Authored (45.8KB); 67 claims; independent Qwen review running' }"
new_s6 = "{ num: 6, title: 'The Treaty and the Annexation (1843-1849)', words: 3300, status: 'done', laneNote: 'Review PASS (91/100); F1-F4 applied; 67 claims verified' }"

assert old_s6 in text, 'old_s6 not matched'
text = text.replace(old_s6, new_s6)

text = text.replace("status: 'in-progress',", "status: 'completed',")
text = text.replace("progress: 95,", "progress: 100,")
text = text.replace("phase: 'P4/P5',", "phase: 'P7.5/P14',")

old_rev = "reviewLanes: 'Independent Dual-Lane Review Active (DeepSeek authoring, Qwen review)'"
new_rev = "reviewLanes: 'All 6 Stations Independent Dual-Lane Reviewed and Accepted (100% PASS)'"
assert old_rev in text, 'old_rev not matched'
text = text.replace(old_rev, new_rev)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated page.tsx to 100% completed')
