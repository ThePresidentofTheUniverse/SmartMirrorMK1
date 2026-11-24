#This stores the configurations for handling the database path.
import os
from pathlib import Path

#Grabs the absolute file path initially
BASE_DIR = Path(__file__).resolve().parent
#Overrides the directory location
DB_PATH = os.environ.get("SMARTMIRROR_DB", str(BASE_DIR / "smartmirror.db"))
#Creates a path to the tasks config file.
TASK_PATH = os.environ.get("TASKS_YAML", str(BASE_DIR / "tasks.yaml"))
#Creates a path to the alarms config file.
ALARM_PATH = os.environ.get("ALARM_TIMES_YAML", str(BASE_DIR / "alarm_times.yaml"))
#Creates a path to the sound for the alarm
SOUND_PATH = os.environ.get("ALARM_MP3", str(BASE_DIR / "static/audio/alarm.mp3"))