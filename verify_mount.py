import xml.etree.ElementTree as ET

try:
    ET.parse(r'C:\Users\AkshatSinha\Documents\avd\mppsc avd\work\topics\history-modern\avd\staging-h17\17-great-revolt-1857.staged.html')
    print('HTML: Valid XML')
except Exception as e:
    print('HTML Error: ' + str(e))

with open(r'C:\Users\AkshatSinha\Documents\avd\mppsc avd\work\topics\history-modern\avd\staging-h17\17-great-revolt-1857.staged.html', 'r') as f:
    content = f.read()

em = content.count('\u2014')
en = content.count('\u2013')
print('Zero-Dash: em=' + str(em) + ' en=' + str(en))

fig_count = content.count('<figure class="book-illustration"')
print('Mounted figures: ' + str(fig_count))