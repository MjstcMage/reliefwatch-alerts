import csv

WATCHED_LOCATIONS = ["pine reach", "stone bay"]
WATCHED_HAZARDS = ["flood", "wildfire"]


def should_alert(report):
    location = report["location"].strip().lower()
    hazard = report["hazard"].strip().lower()
    status = report["status"].strip().lower()
    return (
        location in WATCHED_LOCATIONS
        and hazard in WATCHED_HAZARDS
        and status == "active"
    )


total = 0
flagged = 0

try:
    with open("reports.csv", newline="", encoding="utf-8") as file:
        for report in csv.DictReader(file):
            total += 1
            if should_alert(report):
                flagged += 1
                print("ALERT", report["location"], report["headline"], sep=" | ")
                print(f'  Source: {report["source"]}')
                print(f'  Why it matched: {report["location"]} is watched, '
                      f'{report["hazard"].lower()} is tracked, and the report is active.')
except FileNotFoundError:
    print("Could not find reports.csv. Open a terminal in the project folder.")
else:
    print(f"Flagged {flagged} of {total} reports.")
