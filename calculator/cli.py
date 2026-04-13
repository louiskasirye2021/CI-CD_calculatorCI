"""Command-line interface for the Calculator CLI."""

from calculator.operations import add, subtract, multiply, divide, power, modulus

OPERATIONS = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
    "5": ("Power", power),
    "6": ("Modulus", modulus),
}


def get_number(prompt: str) -> float:
    """Prompt the user for a number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a numeric value.")


def display_menu() -> None:
    """Print the operations menu."""
    print("\n=============================")
    print("       CALCULATOR CLI        ")
    print("=============================")
    for key, (name, _) in OPERATIONS.items():
        print(f"  {key}. {name}")
    print("  q. Quit")
    print("=============================")


def run() -> None:
    """Main loop for the calculator CLI."""
    print("Welcome to Calculator CLI!")

    while True:
        display_menu()
        choice = input("Select an operation: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("  Invalid choice. Please select a valid option.")
            continue

        operation_name, operation_fn = OPERATIONS[choice]
        a = get_number("  Enter first number: ")
        b = get_number("  Enter second number: ")

        try:
            result = operation_fn(a, b)
            print(f"\n  ✅ {operation_name}({a}, {b}) = {result}")
        except ValueError as e:
            print(f"\n  ❌ Error: {e}")


if __name__ == "__main__":
    run()
