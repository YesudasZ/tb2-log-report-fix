import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT.exists(), "no report.json found"
    assert REPORT.stat().st_size > 0, "report.json is empty"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in /app/access.log (6)."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses in the log (3)."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the single most frequently requested path in the log (/index.html)."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html"
