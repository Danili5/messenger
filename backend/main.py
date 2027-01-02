from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

FRONTEND_DIRECTORY = Path(__file__).resolve().parents[1] / "frontend"
HTML_FILE = FRONTEND_DIRECTORY / "main.html"
CSS_FILE = FRONTEND_DIRECTORY / "main.css"
JS_FILE = FRONTEND_DIRECTORY / "main.js"

application = FastAPI()

@application.get("/")
def root():
    return FileResponse(HTML_FILE)