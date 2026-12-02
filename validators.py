from datetime import datetime

VALID_SEVERITIES = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}

def required(value, field):
    value = str(value).strip()
    if not value:
        raise ValueError(f"{field} is required.")
    return value

def validate_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Date must use YYYY-MM-DD format.") from exc
    return value

def validate_severity(value):
    value = value.strip().upper()
    if value not in VALID_SEVERITIES:
        raise ValueError("Severity must be LOW, MEDIUM, HIGH, or CRITICAL.")
    return value
