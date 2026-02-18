"""Module for filtering and counting logs."""

from collections import Counter


def filter_logs_by_level(logs: list[dict], level: str) -> list[dict]:
    """Filters logs by level."""
    return [log for log in logs if log["log_level"].upper() == level.upper()]


def count_logs_by_level(logs: list[dict]) -> dict[str, int]:
    """Counts number of logs for each level."""
    log_levels = [log["log_level"] for log in logs]
    return dict(Counter(log_levels))
