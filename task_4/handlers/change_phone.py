"""Handler for changing contact phone numbers."""

from .input_error import input_error


@input_error
def change_phone(args, contacts):
    """
    Change phone number for an existing contact.

    Args:
        args: List containing [name, new_phone]
        contacts: Dictionary of contacts

    Returns:
        Success message string

    Raises:
        KeyError: If contact doesn't exist
    """
    # Unpack name and new phone from arguments
    name, new_phone = args
    # Check if contact exists
    if name not in contacts:
        raise KeyError
    # Update phone number
    contacts[name] = new_phone
    return f"Phone number for {name.capitalize()} has been updated."
