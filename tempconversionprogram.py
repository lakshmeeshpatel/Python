unit = input("Enter the unit of temperature (C, F): ")
temperature = float(input("Enter the temperature: "))


if unit == "C":
    converted_temperature = (temperature * 9/5) + 32
    print(f"{temperature}°C is equal to {converted_temperature:.2f}°F.")
elif unit == "F":
    converted_temperature = (temperature - 32) * 5/9
    print(f"{temperature}°F is equal to {converted_temperature:.2f}°C.")
else:
    print("Invalid unit. Please enter either 'C' or 'F'.")



    