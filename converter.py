"""
Unit converter.

Asks the user for a value and a conversion type, then prints the
converted result to 2 decimal places.

Conversions:
    1. km  -> miles
    2. kg  -> pounds (lb)
    3. C   -> F
"""


def km_to_miles(km):
    """Convert kilometres to miles."""
    return km * 0.621371


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    return kg * 2.20462


def celsius_to_fahrenheit(celsius):
    """Convert degrees Celsius to degrees Fahrenheit."""
    return (celsius * 9 / 5) + 32


def main():
    # Show the menu so the user knows which number to pick.
    print("Unit Converter")
    print("1. km  -> miles")
    print("2. kg  -> pounds")
    print("3. C   -> F")

    choice = input("Choose a conversion (1, 2 or 3): ")

    # input() always returns text, so convert the value to a float.
    value = float(input("Enter the value to convert: "))

    if choice == "1":
        result = km_to_miles(value)
        print(f"{value:.2f} km = {result:.2f} miles")
    elif choice == "2":
        result = kg_to_pounds(value)
        print(f"{value:.2f} kg = {result:.2f} lb")
    elif choice == "3":
        result = celsius_to_fahrenheit(value)
        print(f"{value:.2f} C = {result:.2f} F")
    else:
        # Any menu number that is not 1-3 lands here.
        print("Invalid choice. Please pick 1, 2 or 3.")


if __name__ == "__main__":
    main()
