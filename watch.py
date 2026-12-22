import csv

WATCHED_LOCATIONS = ["pine reach", "stone bay"]
TYPES_OF_THREATS = ["flood", "attack", "terrorism", "terrorist", "storm"]
RELIABLE_SOURCES = ["pine reach bulletin", "the nigerian prince chronicles", "juniper vale bulletin"]


with open("reports.csv", "r", encoding = "utf-8") as file:
    dict_file = csv.DictReader(file)

    for entry in dict_file:

        alarm = (entry.get("location").lower().strip() in WATCHED_LOCATIONS and
                entry.get("hazard").lower().strip() in TYPES_OF_THREATS and
                entry.get("status").lower().strip() == "active")

        if (
            alarm and
            entry.get("source").lower().strip() in RELIABLE_SOURCES
         ):
             print("ALARM ISSUED at ", entry.get("location"), " for ", entry.get("hazard"), " from ", entry.get("source"))

        elif alarm and entry.get("source") not in RELIABLE_SOURCES :
            print("ALARM ISSUED at ", entry.get("location"), " for ", entry.get("hazard"), " from UNRELIABLE SOURCE ",
                entry.get("source"))

