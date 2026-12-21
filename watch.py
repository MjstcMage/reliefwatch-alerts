# Start here. Type the Day 1 code below this line.
print("Relief watch is now running")

WATCHED_LOCATIONS = ["pine reach", "montenegro"]
TYPES_OF_THREATS = ["flood", "attack", "terrorism", "terrorist"]
RELIABLE_SOURCES = ["booboo times", "the nigerian prince chronicles"]

REPORT = {
    "location": "Pine Reach",
    "threat": "Flood",
    "status": "ACTIVE",
    "headline": "Pine reach flooded BADLY. OHMYGAWWW",
    "source": "Bulletin board"
}

print(REPORT.get("location")) #NOTE: Both options work. Using .get() method, OR using square brackets (similar to
print(REPORT["headline"])     #accessing from a list)
print("Pine Reach" in REPORT)
print("Pine Reach".lower().strip() in WATCHED_LOCATIONS)

if(
    REPORT["location"].lower().strip() in WATCHED_LOCATIONS and
    REPORT["threat"].lower().strip() in TYPES_OF_THREATS
    ): #NOTE: At the end of the if you need to add a colon

    if REPORT["source"].lower().strip() in RELIABLE_SOURCES:
        print("ALERT ISSUED from reliable source:" + REPORT["source"])
    else:
        print("ALERT ISSUED from less reliable source: " + REPORT["source"])
