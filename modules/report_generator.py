import csv
import json
from datetime import datetime


def generate_report(data, output_file, format_type):
    """
    Генерация отчёта
    """

    current_time = datetime.now().isoformat()

    # ДОБАВЛЯЕМ ДАТУ В КАЖДЫЙ ОБЪЕКТ 
    for item in data:
        item["date"] = current_time

    if format_type == "json":
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    elif format_type == "csv":
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            writer.writerow(["value", "type", "status", "detections", "date"])

            for item in data:
                writer.writerow([
                    item["value"],
                    item["type"],
                    item["status"],
                    item["detections"],
                    item["date"]
                ])
