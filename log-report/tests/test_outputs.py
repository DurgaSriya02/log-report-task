import os
import json
import pytest

REPORT_PATH = "/app/report.json"

def load_report():
    if not os.path.exists(REPORT_PATH):
        return None
    try:
        with open(REPORT_PATH, 'r') as f:
            return json.load(f)
    except Exception:
        return None

def test_criterion_1_file_exists_and_valid_json():
    """Verifies Success Criterion 1: A valid JSON report must be created exactly at /app/report.json."""
    data = load_report()
    assert data is not None, "The report file does not exist or is not valid JSON."

def test_criterion_2_contains_required_metrics():
    """Verifies Success Criterion 2: The JSON object must contain top-level keys 'total_requests', 'error_count', and 'path_distribution'."""
    data = load_report()
    assert data is not None
    assert "total_requests" in data, "Missing top-level key: 'total_requests'"
    assert "error_count" in data, "Missing top-level key: 'error_count'"
    assert "path_distribution" in data, "Missing top-level key: 'path_distribution'"

def test_criterion_3_numerical_accuracy():
    """Verifies Success Criterion 3: Evaluates exact quantitative consistency of counted traffic from the /app/access.log file."""
    data = load_report()
    assert data is not None
    assert data["total_requests"] == 1542, f"Expected 1542 total requests, got {data['total_requests']}"
    assert data["error_count"] == 87, f"Expected 87 errors (status >= 400), got {data['error_count']}"

def test_criterion_4_path_distribution_format():
    """Verifies Success Criterion 4: 'path_distribution' must map absolute path strings to integer hit counts."""
    data = load_report()
    assert data is not None
    dist = data.get("path_distribution", {})
    assert isinstance(dist, dict), "'path_distribution' must be a dictionary object"
    for path, count in dist.items():
        assert path.startswith("/"), f"Path '{path}' must be an absolute path string"
        assert isinstance(count, int), f"Count for path '{path}' must be an integer"