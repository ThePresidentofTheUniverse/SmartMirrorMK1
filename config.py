#This stores the configurations for handling the database path.
import os
from pathlib import Path

#Grabs the absolute file path initially
BASE_DIR = Path(__file__).resolve().parent
#Overrides the directory location
DB_PATH = os.environ.get("SMARTMIRROR_DB", str(BASE_DIR / "smartmirror.db"))

TASK_PATH = os.environ.get("TASKS_YAML", str(BASE_DIR / "tasks.yaml"))