def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

print("Temperature Converter")

while True:
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    choice = input("Choose an option (1-3): ")

    if choice == "3":
        print("Goodbye!")
        break

    if choice not in ("1", "2"):
        print("Please choose 1, 2 or 3.")
        continue

    try:
        value = float(input("Enter the temperature: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == "1":
        print(f"{value}°C = {celsius_to_fahrenheit(value):.2f}°F")
    else:
        print(f"{value}°F = {fahrenheit_to_celsius(value):.2f}°C")
