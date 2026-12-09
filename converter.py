def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def km_to_miles(kilometres):
    """Convert kilometres to miles."""
    return kilometres * 0.621371


def kg_to_pounds(kilograms):
    """Convert kilograms to pounds."""
    return kilograms * 2.20462


def read_number(prompt):
    """Read a valid number; return None for blank or invalid input."""
    raw_value = input(prompt).strip()
    if not raw_value:
        print("Input cannot be blank.")
        return None
    try:
        return float(raw_value)
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    while True:
        print("\nUnit Converter")
        print("1. Celsius to Fahrenheit")
        print("2. Kilometres to Miles")
        print("3. Kilograms to Pounds")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "4":
            print("Goodbye!")
            break
        elif choice == "1":
            value = read_number("Enter temperature in Celsius: ")
            if value is not None:
                print(f"{celsius_to_fahrenheit(value):.2f} F")
        elif choice == "2":
            value = read_number("Enter distance in kilometres: ")
            if value is not None:
                print(f"{km_to_miles(value):.2f} miles")
        elif choice == "3":
            value = read_number("Enter weight in kilograms: ")
            if value is not None:
                print(f"{kg_to_pounds(value):.2f} pounds")
        else:
            print("Unknown menu choice. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
