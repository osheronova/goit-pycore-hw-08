#   CLI Bot Assistant --> #   parser + main loop + persistence

import pickle
from objects import AddressBook  # core class
from handlers import (
    add_contact, change_contact, show_phone, show_all,
    add_birthday, show_birthday, birthdays  # all bot methods wrapped by @input_error
)

ADDRESSBOOK_PATH = "addressbook.pkl"


# -------- Persistence (pickle) --------
def save_data(book: AddressBook, filename: str = ADDRESSBOOK_PATH) -> None:
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename: str = ADDRESSBOOK_PATH) -> AddressBook:
    try:
        with open(filename, "rb") as f:
            obj = pickle.load(f)
            return obj if isinstance(obj, AddressBook) else AddressBook()
    except FileNotFoundError:
        return AddressBook()


# -------- Parse input into command and arguments --------
def parse_input(user_input: str):
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command, *args = parts
    return command.lower(), args


# -------- Decorator for input error handling --------
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter user name."
    return inner


def main():
    # Load previous AddressBook state (or empty if file not found)
    book = load_data()
    print("Welcome to the assistant bot!")

    try:
        while True:
            user_input = input("Enter a command: ")
            command, args = parse_input(user_input)

            if command in ("close", "exit"):
                # Save on graceful exit
                save_data(book)
                print("Goodbye!")
                break

            elif command in ("hello", "hi", "hey"):
                print("How can I help you?")

            elif command == "add":
                print(add_contact(args, book))

            elif command == "change":
                print(change_contact(args, book))

            elif command == "phone":
                print(show_phone(args, book))

            elif command == "all":
                print(show_all(args, book))

            # new functionality for birthdays
            elif command == "add-birthday":
                print(add_birthday(args, book))

            elif command == "show-birthday":
                print(show_birthday(args, book))

            elif command == "birthdays":
                print(birthdays(args, book))

            elif command == "":
                continue

            else:
                print("Invalid command.")
    except KeyboardInterrupt:
        # Save if user presses Ctrl+C
        save_data(book)
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
