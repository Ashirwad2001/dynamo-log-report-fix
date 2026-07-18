import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report():
    """Load the generated report."""
    assert REPORT_PATH.exists(), "report.json was not created"

    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists_and_schema():
    """Success Criterion 1: /app/report.json exists and contains exactly the required keys."""
    assert REPORT_PATH.exists(), "report.json was not created"
    report = load_report()

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Success Criterion 2: total_requests equals the number of non-empty log lines."""
    report = load_report()

    assert report["total_requests"] == EXPECTED_REPORT["total_requests"]


def test_unique_ips():
    """Success Criterion 3: unique_ips equals the number of distinct client IPs."""
    report = load_report()

    assert report["unique_ips"] == EXPECTED_REPORT["unique_ips"]


def test_top_path():
    """Success Criterion 4: top_path equals the most frequently requested path."""
    report = load_report()

    assert report["top_path"] == EXPECTED_REPORT["top_path"]