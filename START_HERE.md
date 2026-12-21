# Mini Relief Watch

Can your program tell two headlines apart when one says “flood warning issued” and the other says “flood warning lifted”? Over three sessions, you’ll build a terminal app that scans a small set of fictional reports and prints alerts with a reason and a source.

**Time budget** · Three sessions of about three hours, including time to troubleshoot. Each day ends with a command you can run and output you can check.

## What you’re building

You set the places and hazards you care about. One row in a CSV represents one report. CSV stands for *comma-separated values*. Think of it as a table saved as text. Your app reads the rows and applies three yes-or-no checks.

| Check | Example that passes |
|---|---|
| Is the location watched? | Pine Reach |
| Is the hazard tracked? | Flood |
| Is the report marked active? | Active |

All three must pass. The report's status is supplied in the CSV, so the program can separate active reports from ended warnings and drills. The exercise uses fictional data and runs offline with Python's built-in tools.

| File | Job |
|---|---|
| `watch.py` | The file you write. It starts with one comment. |
| `reports.csv` | Six practice records, ready to read. |
| `solution.py` | The completed version you can run for comparison. |
| `START_HERE.md` | This guide. |

## Day 1 · Flag one report

**Finish line.** Run your script and see one alert. Change its status to `ended` and see the alert disappear.

### First 30 minutes · Run your first program

1. Extract the ZIP. In VS Code, use **File → Open Folder** to open the folder that contains `watch.py`. Open `watch.py` from the file tree.
2. Open **Terminal → New Terminal**. A terminal is where you type commands to run programs. Enter `py -3 --version` on Windows. If that fails, try `python --version`. If you see a Python 3 version, use that same command prefix throughout the guide. On macOS or Linux, try `python3 --version`. If Python is missing, install Python 3 and reopen the editor. [Python downloads](https://www.python.org/downloads/)
3. Type this line inside `watch.py` and save the file.

```python
print("Mini Relief Watch is ready")
```

4. In the terminal, run `py -3 watch.py`. Substitute `python watch.py` or `python3 watch.py` if that was the prefix that worked. You should see `Mini Relief Watch is ready`. If the terminal says it can't open `watch.py`, type `dir` on Windows or `ls` on macOS or Linux. You should see `watch.py` and `reports.csv` in the list. Open a terminal in that folder.

### Next 45 minutes · Give the program one report

Replace the greeting in `watch.py` with this block. Type it yourself and run it after saving.

```python
WATCHED_LOCATIONS = ["pine reach", "stone bay"]
WATCHED_HAZARDS = ["flood", "wildfire"]

report = {
    "location": "Pine Reach",
    "hazard": "Flood",
    "status": "ACTIVE",
    "headline": "North Road flood warning issued",
    "source": "Pine Reach Bulletin",
}

print(report["headline"])
```

- A **variable** is a name you give to a value. `=` assigns the value on the right to the name on the left. The uppercase names mark settings you intend to leave alone while the program runs.
- A **string** is text in quotes. A **list** holds multiple values between square brackets, separated by commas. `WATCHED_LOCATIONS[0]` reads the first value. `"pine reach" in WATCHED_LOCATIONS` asks whether that exact string is an item in the list.
- A **dictionary** gives names to the values that belong to one report. `"headline": "North Road flood warning issued"` pairs a field name, or *key*, with its value. `report["headline"]` asks for that value.

**Check yourself.** Predict `print(report["source"])` before trying it. Then run `print("Pine Reach" in WATCHED_LOCATIONS)`. Why does it print `False`? Python compares the actual letters, including capitalization.

### Next 65 minutes · Decide whether to alert

Keep the lists and dictionary above. Replace the last `print(report["headline"])` line with the block below.

```python
location = report["location"].strip().lower()
hazard = report["hazard"].strip().lower()
status = report["status"].strip().lower()

if (
    location in WATCHED_LOCATIONS
    and hazard in WATCHED_HAZARDS
    and status == "active"
):
    print("ALERT", report["location"], report["headline"], sep=" | ")
else:
    print("No alert for this report.")
```

1. `.strip()` removes whitespace from the edges of text. `.lower()` returns lowercase text. Together they turn `" Pine Reach "` into `"pine reach"` for comparison. The original field is still available for display.
2. `in` checks list membership. `==` asks whether two values are equal. Every check gives `True` or `False`. `and` gives `True` only when every check is true.
3. `if` runs its four-space-indented block when the condition passes. The colon ends the condition. The parentheses let you put the condition on several lines. `else` handles the other case. `sep=" | "` tells `print` what to place between its arguments.

Expected output

```text
ALERT | Pine Reach | North Road flood warning issued
```

### Last 40 minutes · Test one change at a time

Restore the original report after each test. Save and run after changing a field.

| Change | Predict |
|---|---|
| Set `status` to `"ended"` | No alert. |
| Set `location` to `"Juniper Vale"` | No alert. |
| Set `hazard` to `"Storm"` | No alert. |
| Set `location` to `"  PINE REACH  "` | The check passes. Displayed text keeps the original spaces and case. |

If you get an `IndentationError`, check that the lines under `if` and `else` each start with four spaces. Read the last line of the error message first, then look at the file and line number above it.

## Day 2 · Read six reports

**Finish line.** Run the same command and see two alerts plus `Flagged 2 of 6 reports.`

### First 35 minutes · Understand the CSV

Open `reports.csv` in your editor. The first row names the columns. The next row supplies one value for each name in the same order.

```csv
location,hazard,status,headline,source
Pine Reach,Flood,ACTIVE,North Road flood warning issued,Pine Reach Bulletin
```

Python's built-in `csv.DictReader` uses that header to give you one dictionary per data row. On Day 1 you wrote one dictionary yourself. Today the reader makes one for each row, and a loop runs the same check every time.

A **loop** repeats a block. Try this in a separate temporary Python file if the syntax is new. It prints an alert label for each city in order. You can read each new value using the name `city`.

```python
cities = ["Pine Reach", "Stone Bay"]
for city in cities:
    print("Watching", city)
```

### Next 75 minutes · Replace the single report with a loop

1. In `watch.py`, put `import csv` at the top. `import` makes tools from a module available in your program. Keep the two settings lists directly beneath the import.
2. Delete the hand-written `report = {...}` and everything beneath it. Below your settings, type this block.

```python
total = 0
flagged = 0

with open("reports.csv", newline="", encoding="utf-8") as file:
    for report in csv.DictReader(file):
        total += 1
        location = report["location"].strip().lower()
        hazard = report["hazard"].strip().lower()
        status = report["status"].strip().lower()

        if (
            location in WATCHED_LOCATIONS
            and hazard in WATCHED_HAZARDS
            and status == "active"
        ):
            flagged += 1
            print("ALERT", report["location"], report["headline"], sep=" | ")

print(f"Flagged {flagged} of {total} reports.")
```

- `with open(...) as file:` opens the CSV and automatically closes it when the indented block ends. `encoding="utf-8"` tells Python how to read the text. `newline=""` lets the CSV reader handle line endings.
- `for report in csv.DictReader(file):` gives each row in turn the name `report`. `total += 1` adds one to the counter for every row. `flagged += 1` runs only on a matching row, because it sits inside `if`.
- The `f` before the last string inserts the values inside the braces. The summary is flush left so it prints after the entire loop, once.

Expected output

```text
ALERT | Pine Reach | North Road flood warning issued
ALERT | Stone Bay | Wildfire reported near the old quarry
Flagged 2 of 6 reports.
```

### Last 70 minutes · Prove your settings do something

- Add `"juniper vale"` to the locations list, with a comma between entries. The total stays **6** and flagged increases to **3**. Restore the original list.
- Add `"storm"` to the hazards list. A different report should be flagged and the count should again be **3 of 6**. Restore the original list.
- Temporarily set `WATCHED_LOCATIONS = []`. An empty list has no members, so you should see **0 of 6**. Restore the original list.
- Trace one rejected row on paper. Use the three questions at the top and put a check beside each one that passes. The Stone Bay drill should pass the location and hazard checks. Its status makes the final decision false.

If you get `KeyError: 'location'`, check that the first line of `reports.csv` matches the header shown above. If the summary prints six times, check its indentation. Use the remaining time as troubleshooting buffer.

## Day 3 · Finish the alert output and handle a missing file

**Finish line.** Show a source and reason for each alert, retain the same count, and handle a missing CSV with a readable message.

### First 55 minutes · Name the decision

Insert this function below the settings lists and above `total = 0`.

```python
def should_alert(report):
    location = report["location"].strip().lower()
    hazard = report["hazard"].strip().lower()
    status = report["status"].strip().lower()
    return (
        location in WATCHED_LOCATIONS
        and hazard in WATCHED_HAZARDS
        and status == "active"
    )
```

A **function** is a named block of code you can call. `def should_alert(report):` defines a function that accepts one input. The name `report` inside the function refers to the dictionary passed in on this call. `return` sends the Boolean answer back to the caller. It gives the loop an answer to act on without printing anything itself.

In the loop, delete the three normalization lines and the old multi-line `if` condition. Put `if should_alert(report):` right after `total += 1`, at the same indentation level. Leave the counter and alert inside the `if`. Run it. The two alerts and the count should come out exactly as on Day 2.

### Next 75 minutes · Print evidence and recover from a missing CSV

Keep the import, lists, and function. Replace everything from `total = 0` to the bottom of `watch.py` with this final block.

```python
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
```

The `try` block attempts the read. `except FileNotFoundError` handles the specific error raised when the named file is missing. The `else` attached to `try` runs after a successful read, so you get a count only when the file was read. In the two-line reason, Python joins adjacent f-strings inside the same parentheses. The outer single quotes let you use double quotes for the dictionary keys.

Expected output

```text
ALERT | Pine Reach | North Road flood warning issued
  Source: Pine Reach Bulletin
  Why it matched: Pine Reach is watched, flood is tracked, and the report is active.
ALERT | Stone Bay | Wildfire reported near the old quarry
  Source: Stone Bay Bulletin
  Why it matched: Stone Bay is watched, wildfire is tracked, and the report is active.
Flagged 2 of 6 reports.
```

### Last 50 minutes · Run your final checks

1. **Normal run.** Confirm two alerts, both with their source, and **2 of 6** in the summary.
2. **New input.** Add the line below to the bottom of the CSV. Expect **3 of 7**. Remove the added line after the check.

   ```csv
   Pine Reach,Wildfire,Active,Hillside fire reported,Pine Reach Bulletin
   ```

3. **Missing file.** Temporarily change the path inside `open(...)` to `"missing.csv"`. Run the program and check for the readable message. Restore `"reports.csv"`.
4. **Explain your app in one minute.** “The CSV gives me reports. A loop handles each row. A function checks location, hazard, and status. Passing rows become alerts with the original headline and source.” Now explain why an active flood in Juniper Vale is skipped.

If you're stuck, compare your script with `solution.py`, one section at a time. To see the finished behavior, run `py -3 solution.py` or use the same Python prefix you used for `watch.py`.

**Pattern you can reuse** · Read one record, turn the requirement into yes-or-no checks, test one changed input at a time, then repeat the decision over a list or file.
