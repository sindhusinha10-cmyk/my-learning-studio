for p in [".cache/avd-070-mail/mail-r2.md", ".cache/avd-070-mail/mail-chief.md"]:
    t = open(p, encoding="utf-8").read()
    print(p, "em", t.count("\u2014"), "en", t.count("\u2013"), "nonascii", sum(1 for c in t if ord(c) > 127))
