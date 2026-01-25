import csv
import json


def write_alerts_csv(alerts, file_path):
    with open(file_path,"w",newline='', encoding='utf-8') as output_csv:
        fieldnames = ["hour","count","type"]
        writer = csv.DictWriter(output_csv, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(alerts)
    


def write_alerts_json(alerts, file_path):
    """
    Writes alerts to a JSON file.
    """
    with open(file_path, 'w', encoding='utf-8') as json_file:
        json.dump(alerts, json_file, indent=4)

