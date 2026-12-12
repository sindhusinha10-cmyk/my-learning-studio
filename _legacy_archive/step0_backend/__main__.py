"""Run: python -m step0_backend  (requires STEP0_TOKEN; binds 127.0.0.1 by default)."""
import os
import uvicorn

from .app import create_app
from .config import Settings

app = create_app(Settings.from_env())

if __name__ == "__main__":
    uvicorn.run(app, host=os.environ.get("STEP0_HOST", "127.0.0.1"), port=int(os.environ.get("STEP0_PORT", "8765")))
