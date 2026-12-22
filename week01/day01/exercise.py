from dataclasses import dataclass

@dataclass(frozen = True)
class Request:
    pat: str
    status: int
    latency_ms: float

def prase_line(line: str) -> Request:
    raise NotImplementedError

def prase_logs(lines: list[str]) -> list[Request]:
    raise NotImplementedError

def server_error(requests: list[Request]) -> list[Request]:
    raise NotImplementedError

def count_by_path(requests: list[Request]) -> dict[str, int]:
    raise NotImplementedError

def average_latency(requests: list[Request]) -> dict[str, float]:
    raise NotImplementedError