import re
import json
import hashlib

with open("targets.json", encoding="utf-8") as f:
    raw = json.load(f)

if isinstance(raw, dict):
    targets = raw.get("targets") or raw.get("personas") or []
else:
    targets = raw

with open("dossier-raw.md", encoding="utf-8") as f:
    dossier = f.read()

key = {}

def token(identity):
    value = "PERSONA_" + hashlib.sha1(
        identity.lower().encode()
    ).hexdigest()[:8].upper()
    key.setdefault(value, identity)
    return value

redacted = dossier

for person in targets:
    email = person.get("email", "")
    name = person.get("name", "")

    if email:
        redacted = redacted.replace(email, token(email))

    if name:
        person_token = token(name)
        for part in [name] + name.split():
            redacted = re.sub(
                r"\b" + re.escape(part) + r"\b",
                token(part) if part != name else person_token,
                redacted,
                flags=re.IGNORECASE
            )

aliases = {
    "lfisher": "Lena Fisher",
    "kosei": "Kwame Osei"
}

for alias, person_name in aliases.items():
    redacted = re.sub(
        r"\b" + re.escape(alias) + r"\b",
        token(person_name),
        redacted,
        flags=re.IGNORECASE
    )

redacted = re.sub(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    lambda match: token(match.group(0)),
    redacted
)

with open("dossier-redacted.md", "w", encoding="utf-8") as f:
    f.write(redacted)

with open("redaction-key.csv", "w", encoding="utf-8") as f:
    f.write("token,real_identity\n")
    for value, identity in sorted(key.items()):
        f.write(f"{value},{identity}\n")

print(
    f"[+] tokenized {len(key)} identities into "
    "dossier-redacted.md and redaction-key.csv"
)
