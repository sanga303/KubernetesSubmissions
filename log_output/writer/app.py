import os
import time
import uuid
from datetime import datetime, timezone

LOG_FILE = os.environ.get("LOG_FILE", "/usr/src/app/files/log.txt")
INTERVAL = 5

random_string = str(uuid.uuid4())    # created once at startup


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)   # make sure the folder exists

next_tick = time.monotonic()
while True:
    line = f"{now_iso()}: {random_string}"
    with open(LOG_FILE, "a") as f:    # "a" = append: add the line at the end
        f.write(line + "\n")
    print(line, flush=True)           # also visible with kubectl logs
    next_tick += INTERVAL
    time.sleep(max(0, next_tick - time.monotonic()))
