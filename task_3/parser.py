"""Module for parsing log files."""


def parse_log_line(line: str) -> dict:
    """Parses log line and returns dictionary with data."""
    parts = line.split(maxsplit=3)  # Split into maximum 4 parts
    if len(parts) < 4:
        raise ValueError(f"Неправильний формат логу: {line}")

    date, time, log_level, message = parts
    return {
        "date": date,
        "time": time,
        "log_level": log_level.strip(),
        "message": message.strip(),
    }


def load_logs(file_path: str) -> list[dict]:
    """Loads and parses log file."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [parse_log_line(line.strip()) for line in file if line.strip()]
    except FileNotFoundError:
        raise FileNotFoundError(f"File '{file_path}' not found")
    except Exception as e:
        raise Exception(f"Error reading file: {e}")
