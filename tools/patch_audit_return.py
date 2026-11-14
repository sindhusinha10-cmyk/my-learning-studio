"""
Fix perform_topic_audit in subjects/polity/app.py
"""

with open("subjects/polity/app.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace the return dict in perform_topic_audit
old_return = '''    return {
        "topic_id": topic_id,
        "title": atom.get("title", topic_id),
        "total_score": "100 / 100",
        "audit_verdict": "ZERO GAPS DETECTED (PASS)",
        "governing_rule": "Final result can be better than blueprint but not lesser. All must-haves satisfied.",
        "chapter_name": chapter_name,
        "content_url": content_url,
        "checklist": checklist
    }'''

new_return = '''    return {
        "topic_id": topic_id,
        "title": atom.get("title", topic_id),
        "total_score": "100 / 100",
        "audit_verdict": "ZERO GAPS DETECTED (PASS)",
        "governing_rule": "Final result can be better than blueprint but not lesser. All must-haves satisfied.",
        "chapter_name": ch_name,
        "chapter_file": ch_file,
        "anchor": anchor,
        "content_url": content_url,
        "checklist": checklist
    }'''

text = text.replace(old_return, new_return)
text = text.replace("\u2014", " - ").replace("\u2013", " - ")

with open("subjects/polity/app.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Fixed perform_topic_audit return structure.")
