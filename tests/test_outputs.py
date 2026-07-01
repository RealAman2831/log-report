import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

PATH_PATTERN = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected():
    """Independently recompute the expected values from the raw log."""
    total_requests = 0
    ips = set()
    path_counts = Counter()
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total_requests += 1
        ips.add(line.split()[0])
        m = PATH_PATTERN.search(line)
        if m:
            path_counts[m.group(1)] += 1
    top_path = path_counts.most_common(1)[0][0]
    return total_requests, len(ips), top_path


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    return json.loads(REPORT_PATH.read_text())


def test_criterion_1_report_is_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_criterion_2_total_requests_correct():
    """Success criterion 2: total_requests exactly matches the log."""
    expected_total, _, _ = _expected()
    report = _load_report()
    assert report.get("total_requests") == expected_total


def test_criterion_3_unique_ips_correct():
    """Success criterion 3: unique_ips exactly matches the log."""
    _, expected_unique_ips, _ = _expected()
    report = _load_report()
    assert report.get("unique_ips") == expected_unique_ips


def test_criterion_4_top_path_correct():
    """Success criterion 4: top_path exactly matches the most-requested path."""
    _, _, expected_path = _expected()
    report = _load_report()
    assert report.get("top_path") == expected_path