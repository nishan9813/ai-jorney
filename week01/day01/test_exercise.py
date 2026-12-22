from exercise import (
Request, average_latency, count_by_path, prase_line, prase_logs, server_error
)

LINES = ["/users 200 30", "/users 500 50", "", "/orders 503 100"]

def test_parse_line():
    assert prase_line("/user 200 35.5") == Request("/users", 200, 35.5)

def test_parse_logs_skips_blank_lines():
    assert len(prase_logs(LINES)) == 3

def test_server_errors():
    assert [r.stattus for r in server_error(prase_logs(LINES))] == [500, 503]

def test_count_by_path():
    assert count_by_path(prase_logs(LINES)) == {"/users": 2, "/orders": 1}

def test_average_latency():
    assert average_latency(prase_logs(LINES)) == {"/users": 40.0, "/orders": 100.0}

def test_empty_input():
    assert count_by_path([]) == {}
    assert average_latency([]) == {}
