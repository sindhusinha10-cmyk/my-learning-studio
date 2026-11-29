t = open(".cache/avd-070-mail/mail-chief-pause.md", encoding="utf-8").read()
print("em", t.count(chr(8212)), "en", t.count(chr(8211)), "nonascii", sum(1 for c in t if ord(c) > 126), "chars", len(t))
