"""Main module for log file analysis."""

import sys
from pathlib import Path

from parser import load_logs
from filters import filter_logs_by_level, count_logs_by_level
from display import display_log_counts, display_filtered_logs


def main():
    """Main program function."""
    # Check arguments
    if len(sys.argv) < 2:
        print("Використання: python main.py <шлях_до_файлу> [рівень_логування]")
        print("Приклад: python main.py logfile.log ERROR")
        sys.exit(1)

    # Get file path
    log_file_path = Path(sys.argv[1])

    # If path is relative, search in script directory
    if not log_file_path.is_absolute():
        log_file_path = Path(__file__).parent / log_file_path

    try:
        # Load logs
        logs = load_logs(str(log_file_path))

        # Count and display statistics
        counts = count_logs_by_level(logs)
        display_log_counts(counts)

        # Filter by level if specified
        if len(sys.argv) > 2:
            level = sys.argv[2]
            filtered_logs = filter_logs_by_level(logs, level)
            display_filtered_logs(filtered_logs, level)

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
