# Healthcare Safe Logging

A small pipeline that stops sensitive patient data from leaking into log files.
Every log line is cleaned, independently checked, and written to the secure log
only if it passes. Anything suspicious is blocked.

> Educational project. It uses fake data only and is not a compliance product.

## How it works

    raw log line
         |
         v
    logs_sanitizer.py      hides sensitive data
         |
         v
    privacy_validator.py   second, independent check
         |
         v
    secure_logger.py       writes to secure.log if clean,
                           otherwise records only the reason in blocked.log

## What gets protected

| Data | Treatment |
|---|---|
| Email, phone, national ID, date of birth | Replaced with a tag such as [EMAIL] |
| Patient name, diagnosis | Replaced with [NAME] and [DIAGNOSIS] |
| Medical record number | Pseudonymized with a salted SHA-256 code, so one patient can still be followed across events without being identified |
| Unknown number formats | Caught by the validator when 10 or more digits appear in a row |

## Design principles

- Defense in depth: the sanitizer cleans, the validator double-checks
- Fail closed: if a line still looks unsafe, it is not written
- Blocked lines are never stored, only the reasons for blocking them
- Least privilege: output files are set to permission 600 (owner only)

## Structure

    generate_logs.py       creates fake raw logs, including one tricky line
    logs_sanitizer.py      regex-based cleaning and pseudonymization
    privacy_validator.py   checks cleaned lines for leftovers
    secure_logger.py       the final gate that writes the output files

## Setup

Python 3 only. No extra packages are needed.

## Run

    python3 generate_logs.py
    python3 secure_logger.py
    cat secure.log
    cat blocked.log

Expected result: Written: 8 Blocked: 1

The blocked line is a phone number in a format the sanitizer does not know
(+92 300 1234567). The validator catches it, which shows why a second check matters.

## Example

Before:

    action=record_viewed name="Ali Khan" email=ali.khan@example.com phone=0300-1234567

After:

    action=record_viewed name="[NAME]" email=[EMAIL] phone=[PHONE]

## Roadmap

- Add more patterns (card numbers, addresses)
- Move the salt to an environment variable
- Add automated tests

## Author

*Farhad Ali Zahid*
AI Operations student at Al Nafi (Linux, AWS, Cloud, DevOps)
Connect with me on [LinkedIn](https://www.linkedin.com/in/farhad-ali-zahid-99a846446)

Built as part of my learning journey towards AIOps and DevSecOps.
