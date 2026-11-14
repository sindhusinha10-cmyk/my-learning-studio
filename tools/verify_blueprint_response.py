import urllib.request

r = urllib.request.urlopen('http://127.0.0.1:8095/blueprint')
html = r.read().decode('utf-8')
print('Status:', r.status)
print('Contains Regulating Act:', 'Regulating Act of 1773' in html)
print('Contains Mansabdari:', 'Mansabdari' in html)
print('Actual Content link in html:', '01b-company-rule.html' in html and '#p2-s3' in html)
print('Contains Run Forensic Audit:', 'Run Forensic Audit' in html)
print('Contains Cross-Book Coverage:', 'Cross-Book Coverage Comparison' in html)
print('Contains Chapter Selector:', 'Filter By Chapter:' in html)
