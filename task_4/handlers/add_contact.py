"""Handler for adding new contacts."""

from .input_error import input_error


@input_error
def add_contact(args, contacts):
    """
    Add a new contact to the contacts dictionary.

    Args:
        args: List containing [name, phone]
        contacts: Dictionary of contacts

    Returns:
        Success message string
    """
    # Unpack name and phone from arguments
    name, phone = args
    # Add contact to dictionary
    contacts[name] = phone
    return f"Contact '{name}' added."
