import os
from datetime import datetime
from logs_sanitizer import sanitize
from privacy_validator import find_violations

RAW_FILE = "raw.log"
SECURE_FILE = "secure.log"
BLOCKED_FILE = "blocked.log"


def write_line(path, text):
    with open(path, "a") as f:
        f.write(text + "\n")
    os.chmod(path, 0o600)


def secure_write(raw_line):
    cleaned = sanitize(raw_line)
    problems = find_violations(cleaned)
    now = datetime.now().isoformat(timespec="seconds")
    if problems:
        write_line(BLOCKED_FILE, now + " BLOCKED reasons=" + ",".join(problems))
        return False
    write_line(SECURE_FILE, now + " " + cleaned)
    return True


def run():
    for path in (SECURE_FILE, BLOCKED_FILE):
        if os.path.exists(path):
            os.remove(path)
    passed = 0
    blocked = 0
    with open(RAW_FILE) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if secure_write(line):
                passed += 1
            else:
                blocked += 1
    print("Written:", passed, "Blocked:", blocked)


run()
