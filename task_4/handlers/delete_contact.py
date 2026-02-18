"""Handler for deleting contacts."""

from .input_error import input_error


@input_error
def delete_contact(args, contacts):
    """
    Delete a contact from the contacts dictionary.

    Args:
        args: List containing [name]
        contacts: Dictionary of contacts

    Returns:
        Success message string

    Raises:
        KeyError: If contact doesn't exist
    """
    # Extract name from arguments
    name = args[0]
    # Check if contact exists
    if name not in contacts:
        raise KeyError
    # Delete contact from dictionary
    del contacts[name]
    return f"Contact '{name}' deleted."
