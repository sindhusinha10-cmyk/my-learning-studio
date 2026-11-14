with open("polity/book/01b-company-rule.html", "r", encoding="utf-8") as f:
    text = f.read()

pos = text.find('id="p2-s3"')
if pos != -1:
    print(text[pos:pos+2500])
