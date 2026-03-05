from pathlib import Path
import json

DATA_DIR = Path("data")

DATA_FILE = DATA_DIR / "issues.json"
# DATA_FILE is usually a Path object from pathlib

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE,"r") as f:
            """Opens the file in read mode ("r")

            f is the file object

            with ensures the file closes automatically"""
            content = f.read()
            if content.strip():
                #strip() removes spaces and newline characters.
                return json.loads(content)
            
    return []

def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok = True)
    """Parameter	Meaning
    parents=True	create parent folders if missing
    exist_ok=True	don't crash if folder exists"""
    with open(DATA_FILE,"w") as f:
        json.dump(data,f,indent=2)