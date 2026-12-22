import csv

WATCHED_LOCATIONS = ["pine reach", "stone bay"]
TYPES_OF_THREATS = ["flood", "attack", "terrorism", "terrorist", "storm"]
RELIABLE_SOURCES = ["pine reach bulletin", "the nigerian prince chronicles", "juniper vale bulletin"]

def check_alert(entry: dict) -> int:
    alert = (entry.get("location").lower().strip() in WATCHED_LOCATIONS and
     entry.get("hazard").lower().strip() in TYPES_OF_THREATS and
     entry.get("status").lower().strip() == "active")

    if alert and entry.get("source").lower().strip() in RELIABLE_SOURCES:
        return 0
    elif alert and entry.get("source").lower().strip() not in RELIABLE_SOURCES:
        return 1
    else:
        return 2


with open("reports.csv", "r", encoding = "utf-8") as file:
    dict_file = csv.DictReader(file)
    flagged = 0
    total = 0
    for entry in dict_file:
        total += 1

        match check_alert(entry):
            case 0:
                print("ALARM ISSUED at ", entry.get("location"), " for ", entry.get("hazard"), " from ", entry.get("source"))
                flagged += 1
            case 1:
                print("ALARM ISSUED at ", entry.get("location"), " for ", entry.get("hazard"), " from UNRELIABLE SOURCE ",
                      entry.get("source"))
                flagged += 1
            case 2:
                continue

    print(flagged, " out of ", total, " reports flagged as relevant for threats")
