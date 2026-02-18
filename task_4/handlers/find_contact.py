"""Handler for finding and displaying contact information."""

from .input_error import input_error


@input_error
def find_contact(args, contacts):
    """
    Find and display phone number for a contact.

    Args:
        args: List containing [name]
        contacts: Dictionary of contacts

    Returns:
        Formatted string with contact information

    Raises:
        KeyError: If contact doesn't exist
    """
    # Extract and normalize name
    name = args[0].lower()
    # Check if contact exists
    if name not in contacts:
        raise KeyError
    # Return formatted contact information
    return f"Name: {name.capitalize()}, Phone: {contacts[name]}"
