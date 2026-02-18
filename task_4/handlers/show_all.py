"""Handler for displaying all contacts."""

from .input_error import input_error


@input_error
def show_all(contacts):
    """
    Display all contacts in the contacts dictionary.

    Args:
        contacts: Dictionary of contacts

    Returns:
        Formatted string with all contacts or message if empty
    """
    # Check if contacts dictionary is empty
    if not contacts:
        return "No contacts found."
    else:
        # Build list of formatted contact strings
        result = []
        for name, phone in contacts.items():
            result.append(f"Name: {name.capitalize()}, Phone: {phone}")
        # Join all contacts with newlines
        return "\n".join(result)
