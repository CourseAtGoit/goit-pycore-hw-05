"""Module for displaying results."""

from tabulate import tabulate


def display_log_counts(counts: dict[str, int]) -> None:
    """Displays table with log count for each level."""
    headers = ["Log Level", "Count"]
    table_data = [[level, count] for level, count in counts.items()]
    print("\n" + tabulate(table_data, headers=headers, tablefmt="grid"))


def display_filtered_logs(logs: list[dict], level: str) -> None:
    """Displays filtered logs."""
    if not logs:
        print(f"\nNo logs found with level '{level.upper()}'.")
        return

    print(f"\nLog details for level '{level.upper()}':")
    print("-" * 60)
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['message']}")
