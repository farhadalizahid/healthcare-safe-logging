import re

CHECKS = [
    ("email", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("mrn", re.compile(r"MRN-\d+")),
    ("name", re.compile(r'\bname="(?!\[)[^"]*"')),
    ("diagnosis", re.compile(r'\bdiagnosis="(?!\[)[^"]*"')),
    ("dob", re.compile(r"\b(19|20)\d{2}-\d{2}-\d{2}\b")),
]

LONG_NUMBER = re.compile(r"\d{10,}")


def find_violations(line):
    problems = []
    for label, regex in CHECKS:
        if regex.search(line):
            problems.append(label)
    squeezed = re.sub(r"[\s+-]", "", line)
    if LONG_NUMBER.search(squeezed):
        problems.append("long_number")
    return problems


def is_clean(line):
    return len(find_violations(line)) == 0
