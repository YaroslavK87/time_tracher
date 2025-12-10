import argparse
import time
import json
import csv
import sys
from tabulate import tabulate
from datetime import datetime


def save_history(history: list):
    with open("history.json", "w") as f:
        json.dump(history, f, indent=4)


def load_history():
    try:
        with open("history.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def track_activity(activity_name: str):
    result = []
    start = datetime.now()
    print(f"Tracking activity {activity_name}. Pres Ctrl + C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        end = datetime.now()
        duration = end - start
        result.append([activity_name, start.strftime("%H:%M:%S"), end.strftime("%H:%M:%S"), duration])
        entry_data = {
            "activity": activity_name,
            "start": start.strftime("%H:%M:%S"),
            "end": end.strftime("%H:%M:%S"),
            "duration": str(duration)
        }
        history = load_history()
        history.append(entry_data)
        save_history(history)
        print("\nTime tracked:")
        print(tabulate(result, headers=["Activity", "Start time", "End time", "Duration"]))
        print("\nCall python main.py --history (table/json/csv) to display the history")


def print_history(history_format: str):
    history = load_history()
    if history_format == "table":
        rows = [[i["activity"],i["start"],i["end"],i["duration"]] for i in history]
        print(tabulate(rows, headers=["Activity", "Start time", "End time", "Duration"]))
    elif history_format == "json":
        print(json.dumps(history, indent=4))
    elif history_format == "csv":
        writer = csv.writer(sys.stdout)
        writer.writerow(["Activity", "Start time", "End time", "Duration"])
        for i in history:
            writer.writerow([i["activity"],i["start"],i["end"],i["duration"]])


def main():
    parser =argparse.ArgumentParser()
    parser.add_argument("activity", nargs="?")
    parser.add_argument("--history", choices=["table", "json", "csv"])
    args = parser.parse_args()
    if args.history:
        print_history(args.history)
    if args.activity:
        track_activity(args.activity)


if __name__ == "__main__":
    main()
