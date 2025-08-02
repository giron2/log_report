import pytest
from collections import defaultdict
from main import parse_log_file, generate_report

TEST_LOG_ENTRIES = [
    '{"url": "/api/users", "response_time": 100, "@timestamp": "2023-10-01T12:00:00"}\n',
    '{"url": "/api/users", "response_time": 200, "@timestamp": "2023-10-01T12:01:00"}\n',
    '{"url": "/api/products", "response_time": 150, "@timestamp": "2023-10-02T12:00:00"}\n',
    'INVALID_JSON\n',
]

EXPECTED_PARSED_DATA = defaultdict(list, {
    "/api/products": [150, 150],
    "/api/users": [200],

})



EXPECTED_REPORT_DATA = [
    ["/api/products", 2, "150.000 ms"],
    ["/api/users", 1, "200.000 ms"],

]


def test_parse_log_file_without_date(): # Тест без фильтрации по дате
    files = ["1.log"]
    result = parse_log_file(files)
    assert result == EXPECTED_PARSED_DATA

def test_parse_log_file_with_date(): # Тест с фильтрацией по дате
    files = ["1.log"]
    date = "2023-10-01"
    result = parse_log_file(files, date)
    expected = defaultdict(list, {"/api/users": [200]})
    assert result == expected

def test_generate_report(): # Тест генераций отчетов
    report = generate_report(EXPECTED_PARSED_DATA)
    assert report == EXPECTED_REPORT_DATA
