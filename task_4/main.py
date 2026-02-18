"""Main module for contact assistant bot."""

from handlers import *


def main():
    """
    Main function that runs the contact assistant bot.

    Manages contact dictionary and processes user commands in a loop.
    """
    # Initialize contacts dictionary with sample data
    contacts = {"anna": "1234567890", "bob": "0987654321", "carol": "5555555555"}

    # Command dispatcher: maps command names to handler functions
    commands = {
        "add": lambda args: add_contact(args, contacts),
        "all": lambda args: show_all(contacts),
        "phone": lambda args: find_contact(args, contacts),
        "change": lambda args: change_phone(args, contacts),
        "delete": lambda args: delete_contact(args, contacts),
    }

    print("Welcome to the assistant bot!")

    # Main command processing loop
    while True:
        try:
            # Get and normalize user input
            user_input = input("Enter a command: ").lower().strip()

            # Check for empty input
            if not user_input:
                print("Usage: Please enter a command")
                continue

            # Parse user input into command and arguments
            command, args = parse_input(user_input)

            # Handle exit commands
            if command in ["exit", "close"]:
                print("Goodbye!")
                break
            # Handle greeting command
            elif command == "hello":
                print("How can I help you?")
            # Execute command if it exists in command dispatcher
            elif command in commands:
                # Call the appropriate handler function
                result = commands[command](args)
                # Print result if it's not None
                if result is not None:
                    print(result)
            # Handle unknown commands
            else:
                print("Invalid command.")
        # Handle input format errors
        except ValueError as e:
            print(f"Invalid input format: {e}")
        # Catch any unexpected errors
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
