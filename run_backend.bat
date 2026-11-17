@echo off
set PYTHONPATH=F:/Code by Akshat/mppsc
python -c "import sys; sys.path.insert(0, 'F:/Code by Akshat/mppsc'); from subjects.polity.app import app; import uvicorn; uvicorn.run(app, host='0.0.0.0', port=8095)" > backend.log 2>&1
echo Backend started, PID: %%
type backend.log