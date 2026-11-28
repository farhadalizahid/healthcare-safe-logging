import random

NAMES = ["Ali Khan", "Sara Ahmed", "Usman Raza", "Ayesha Malik", "Bilal Hussain"]
DIAGNOSES = ["diabetes", "hypertension", "asthma", "fracture", "migraine"]
ACTIONS = ["record_viewed", "record_updated", "prescription_issued", "appointment_booked"]


def make_line():
    name = random.choice(NAMES)
    email = name.lower().replace(" ", ".") + "@example.com"
    phone = "0300-" + str(random.randint(1000000, 9999999))
    national_id = (str(random.randint(10000, 99999)) + "-"
                   + str(random.randint(1000000, 9999999)) + "-"
                   + str(random.randint(1, 9)))
    mrn = "MRN-" + str(random.randint(100000, 999999))
    dob = (str(random.randint(1950, 2005)) + "-"
           + str(random.randint(1, 12)).zfill(2) + "-"
           + str(random.randint(1, 28)).zfill(2))
    return ("action=" + random.choice(ACTIONS)
            + ' name="' + name + '"'
            + " email=" + email
            + " phone=" + phone
            + " national_id=" + national_id
            + " mrn=" + mrn
            + " dob=" + dob
            + ' diagnosis="' + random.choice(DIAGNOSES) + '"')


lines = [make_line() for i in range(8)]
lines.append('action=note_added note="caller +92 300 1234567 asked for results"')

with open("raw.log", "w") as f:
    for line in lines:
        f.write(line + "\n")

print("Created raw.log with", len(lines), "fake lines")
