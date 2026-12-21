# Start here. Type the Day 1 code below this line.
print("Relief watch is now running")

WATCHED_LOCATIONS = ["Pine Reach", "Montenegro"]
TYPES_OF_THREATS = ["Flood", "Attack", "Terrorism", "Terrorist"]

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
print("Pine Reach" in WATCHED_LOCATIONS)