import json
import math
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path("history.json")


def load_history():
    """Load saved history, keeping a copy of the file if it is damaged."""
    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            saved = json.load(file)
    except OSError:
        # Stop here, because carrying on could overwrite a good file.
        raise SystemExit(f"Could not open {HISTORY_FILE}. Check it and try again.")
    except ValueError:
        # The file is not valid JSON.
        saved = None

    if isinstance(saved, list):
        return saved

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = HISTORY_FILE.with_name(f"history.damaged-{timestamp}.json")
    HISTORY_FILE.replace(backup)
    print("Your saved history could not be read.")
    print(f"The damaged file was kept as {backup.name}.")
    return []


def save_history(history):
    """Save calculation history to a JSON file."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def get_number(prompt):
    """Ask the user for a valid number."""
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        # float() also accepts "nan" and "inf", which are not usable numbers.
        if math.isfinite(number):
            return number

        print("Invalid input. Please enter a number.")


def format_number(number):
    """Display whole numbers without unnecessary decimal places."""
    if number.is_integer():
        return str(int(number))
    return f"{number:.10g}"


def record_calculation(history, expression, result):
    """Add a calculation to the history."""
    entry = {
        "expression": expression,
        "result": format_number(result),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    history.append(entry)
    save_history(history)


def calculate_basic(operation, symbol):
    first = get_number("Enter the first number: ")
    second = get_number("Enter the second number: ")

    if operation == "add":
        result = first + second

    elif operation == "subtract":
        result = first - second

    elif operation == "multiply":
        result = first * second

    elif operation == "divide":
        if second == 0:
            print("Error: You cannot divide by zero.")
            return

        result = first / second

    elif operation == "power":
        try:
            result = first ** second
        except OverflowError:
            print("Error: The result is too large.")
            return
        except ZeroDivisionError:
            print("Error: Zero cannot be raised to a negative power.")
            return

        # For example, (-8) ** 0.5 has no real answer.
        if isinstance(result, complex):
            print("Error: The result is not a real number.")
            return

    if not math.isfinite(result):
        print("Error: The result is too large.")
        return

    expression = (
        f"{format_number(first)} {symbol} "
        f"{format_number(second)}"
    )

    print(f"\nResult: {format_number(result)}")
    record_calculation(history, expression, result)


def calculate_square_root():
    number = get_number("Enter a number: ")

    if number < 0:
        print("Error: Cannot calculate the square root of a negative number.")
        return

    result = math.sqrt(number)
    expression = f"√{format_number(number)}"

    print(f"\nResult: {format_number(result)}")
    record_calculation(history, expression, result)


def calculate_percentage():
    number = get_number("Enter the total number: ")
    percentage = get_number("Enter the percentage: ")

    result = number * percentage / 100

    if not math.isfinite(result):
        print("Error: The result is too large.")
        return

    expression = (
        f"{format_number(percentage)}% of "
        f"{format_number(number)}"
    )

    print(f"\nResult: {format_number(result)}")
    record_calculation(history, expression, result)


def show_history():
    if not history:
        print("\nNo calculations have been saved yet.")
        return

    print("\n" + "=" * 45)
    print("          CALCULATION HISTORY")
    print("=" * 45)

    for index, entry in enumerate(history, start=1):
        print(
            f"{index}. {entry['expression']} = "
            f"{entry['result']}"
        )
        print(f"   Date: {entry['time']}")

    print("=" * 45)


def clear_history():
    global history

    if not history:
        print("\nYour history is already empty.")
        return

    confirmation = input(
        "Are you sure you want to clear history? (y/n): "
    ).strip().lower()

    if confirmation == "y":
        history = []
        save_history(history)
        print("History cleared successfully.")
    else:
        print("History was not cleared.")


def display_menu():
    print("\n" + "=" * 45)
    print("              SMARTCALC")
    print("         Your Personal Calculator")
    print("=" * 45)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Percentage")
    print("8. View History")
    print("9. Clear History")
    print("0. Exit")
    print("=" * 45)


history = []


def main():
    global history
    history = load_history()

    print("Welcome to SmartCalc!")

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            calculate_basic("add", "+")

        elif choice == "2":
            calculate_basic("subtract", "-")

        elif choice == "3":
            calculate_basic("multiply", "*")

        elif choice == "4":
            calculate_basic("divide", "/")

        elif choice == "5":
            calculate_basic("power", "**")

        elif choice == "6":
            calculate_square_root()

        elif choice == "7":
            calculate_percentage()

        elif choice == "8":
            show_history()

        elif choice == "9":
            clear_history()

        elif choice == "0":
            print("\nThank you for using SmartCalc. Goodbye!")
            break

        else:
            print("Invalid choice. Please select an option from the menu.")


if __name__ == "__main__":
    main()
