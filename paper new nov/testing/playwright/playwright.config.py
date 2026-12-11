BASE_URL = "http://127.0.0.1:8089"
STUDIO_V2_URL = BASE_URL + "/studio-v2"
HEADLESS = True
BROWSER = "chromium"

WORKSPACES = [
    {"id": "intake", "label": "1 Intake and sources", "step": "step0"},
    {"id": "toc", "label": "2 Story and TOC", "step": "step1"},
    {"id": "evidence", "label": "3 Evidence and placement", "step": "step2"},
    {"id": "studio", "label": "4 Teaching studio", "step": "step3"},
    {"id": "proof", "label": "5 Book and proof", "step": "step4"},
    {"id": "release", "label": "6 Release gate", "step": "step5"},
]

WORKSPACE_IDS = [ws["id"] for ws in WORKSPACES]
WORKSPACE_LABELS = [ws["label"] for ws in WORKSPACES]
