"""Decorator for handling input errors in command handlers."""

from functools import wraps


def input_error(func):
    """
    Decorator that wraps handler functions with error handling.

    Catches common exceptions and returns user-friendly error messages.

    Args:
        func: The handler function to wrap.

    Returns:
        Wrapped function with error handling.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return f"Contact not found."
        except IndexError:
            return f"Missing argument."
        except ValueError:
            return f"Enter the arguments for the command."
        except Exception as e:
            return f"An error occurred: {e}"

    return wrapper
