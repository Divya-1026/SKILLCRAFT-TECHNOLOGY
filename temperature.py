def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
def celsius_to_kelvin(c):
    return c + 273.15
def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9
def fahrenheit_to_kelvin(f):
    return (f + 459.67) * 5/9
def kelvin_to_celsius(k):
    return k - 273.15
def kelvin_to_fahrenheit(k):
    return (k * 9/5) - 459.67

degree = "\u00B0"

while True:
    print("\n=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit & Kelvin")
    print("2. Fahrenheit to Celsius & Kelvin")
    print("3. Kelvin to Celsius & Fahrenheit")
    print("4. Exit")

    choice = input("Enter your choice(1-4): ")

    if choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        print(f"{c}{degree}C = {celsius_to_fahrenheit(c):.2f}{degree}F")
        print(f"{c}{degree}C = {celsius_to_kelvin(c):.2f}K")
    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        print(f"{f}{degree}F = {fahrenheit_to_celsius(f):.2f}{degree}C")
        print(f"{f}{degree}F = {fahrenheit_to_kelvin(f):.2f}K")
    elif choice == "3":
        k = float(input("Enter temperature in Kelvin: "))
        print(f"{k}k = {kelvin_to_celsius(k):.2f}{degree}C")
        print(f"{k}K = {kelvin_to_fahrenheit(k):.2f}{degree}F")
    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1-4.")
