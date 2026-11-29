for p in [".cache/avd-070-mail/mail-r2-audit.md",".cache/avd-070-mail/mail-chief-audit.md"]:
    t = open(p, encoding="utf-8").read()
    print(p.split("/")[-1], "em", t.count(chr(8212)), "en", t.count(chr(8211)), "nonascii", sum(1 for c in t if ord(c) > 126))
