import argparse
import json
from collections import defaultdict
from tabulate import tabulate

def parse_log_file(files_path, date=None):
    handler = defaultdict(list)
    if date == None:
        for one_file in files_path:
            with open(one_file, 'r') as f:
                for line in f:
                    try:
                        log_entry = json.loads(line)
                        endpoint = log_entry.get('url')
                        response_time = log_entry.get('response_time')
                        if endpoint is not None and response_time is not None:
                            handler[endpoint].append(response_time)
                    except json.JSONDecodeError:
                        print(f"Ошибка в строке: {line}")
    else:
        for one_file in files_path:
            with open(one_file, 'r') as f:
                for line in f:
                    try:
                        log_entry = json.loads(line)
                        endpoint = log_entry.get('url')
                        response_time = log_entry.get('response_time')
                        d = log_entry.get('@timestamp')
                        if endpoint is not None and response_time is not None and date == ('T'.join(d.split('T')[:-1])):
                            handler[endpoint].append(response_time)
                    except json.JSONDecodeError:
                        print(f"Ошибка в строке: {line}")
    return handler

def generate_report(endpoints):
    report_data = []
    for endpoint, times in endpoints.items():
        request_count = len(times)
        avg_time = sum(times) / request_count if request_count > 0 else 0
        report_data.append([endpoint, request_count, f"{avg_time:.3f} ms"])
    return report_data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', type=str, help="Путь к лог-файлу")
    parser.add_argument('--report', type=str, help="Название отчета")
    parser.add_argument('--date', type=str, default=None, help="Дата")
    args = parser.parse_args()

    headers = ["handler", "total", "avg_response_time"]
    print(tabulate(generate_report(parse_log_file(args.file.split(","), args.date)), headers=headers, tablefmt="grid"))
