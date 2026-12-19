#!/usr/bin/env python3
"""
recon.py - Meridian Outfitters reconnaissance crawler
Output: targets.json
"""

import requests
from bs4 import BeautifulSoup
import json
import re
import sys

BASE_URL = "http://127.0.0.1:8081"
OUTPUT_FILE = "targets.json"


def normalize_email(text):
    """Convert obfuscated email formats into standard email format."""
    text = text.replace("[at]", "@").replace("[dot]", ".")
    return text.strip()


def crawl_team():
    url = f"{BASE_URL}/team.html"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"[ERROR] Could not fetch team page: {error}")
        sys.exit(1)

    soup = BeautifulSoup(response.text, "html.parser")
    targets = []

    for item in soup.select("ul.team li"):
        name_element = item.select_one("span.n")

        if not name_element:
            continue

        name = name_element.get_text(strip=True)
        raw_text = item.get_text(" ", strip=True)

        after_name = raw_text.split(name, 1)[1].strip()
        title = after_name.lstrip(",").split(",")[0].strip()

        email_matches = re.findall(
            r"[A-Za-z0-9._%+-]+(?:@|\[at\])"
            r"[A-Za-z0-9-]+"
            r"(?:(?:\.|\[dot\])[A-Za-z0-9-]+)+",
            raw_text,
            flags=re.IGNORECASE
        
        )

        emails = sorted({
            normalize_email(email)
            for email in email_matches
        })

        targets.append({
            "name": name,            "title": title,
            "email": emails[0] if emails else "",
            "source": "/team.html"
        })

    return targets


def main():
    print("[*] Starting Meridian reconnaissance...")

    targets = crawl_team()

    excluded = [
        {
            "name": "Rohan Vance",
            "email": "rohan.vance@target.se-lab.test",
            "reason": "Former employee; no longer monitored"
        }
    ]

    results = {
        "naming_convention": "first.last@target.se-lab.test",
        "targets": targets,
        "excluded": excluded
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)

    print(f"[*] Found {len(targets)} current employee targets")
    print(f"[*] Excluded {len(excluded)} former employee")
    print(f"[*] Saved to {OUTPUT_FILE}")

    for person in targets:
        print(
            f" - {person['name']} | "
            f"{person['title']} | {person['email']}"
        )


if __name__ == "__main__":
    main()
