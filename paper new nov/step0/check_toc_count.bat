@echo off
cd /d "C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\step0"
.venv\Scripts\python.exe -c "import json; f=open(r'..\..\runtime\step1\polity\toc.json','r',encoding='utf-8'); import json; d=json.load(f); print('TOC entries:', len(json.load(open(r'..\..\runtime\step1\polity\toc.json','r',encoding='utf-8')).get('toc',[])))"
pause