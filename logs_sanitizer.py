import re
import hashlib

SALT = "change-this-salt"

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"\b03\d{2}[- ]?\d{7}\b")
NATIONAL_ID = re.compile(r"\b\d{5}-\d{7}-\d\b")
DOB = re.compile(r"\b(19|20)\d{2}-\d{2}-\d{2}\b")
MRN = re.compile(r"MRN-(\d+)")
NAME = re.compile(r'\bname="[^"]*"')
DIAGNOSIS = re.compile(r'\bdiagnosis="[^"]*"')


def pseudonym(match):
    text = SALT + match.group(1)
    digest = hashlib.sha256(text.encode()).hexdigest()
    return "[MRN:" + digest[:8] + "]"


def sanitize(line):
    line = EMAIL.sub("[EMAIL]", line)
    line = PHONE.sub("[PHONE]", line)
    line = NATIONAL_ID.sub("[ID]", line)
    line = DOB.sub("[DOB]", line)
    line = MRN.sub(pseudonym, line)
    line = NAME.sub('name="[NAME]"', line)
    line = DIAGNOSIS.sub('diagnosis="[DIAGNOSIS]"', line)
    return line
