from datetime import datetime
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parents[1] / "app.log"

def log_message(message:str, level:str="INFO") -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as file:
        file.write(f"[{ts}] [{level.upper()}] {message}\n")