print("===== TEMPERATURE CONVERTER =====")

print("1. Celcius to Fahrenheit")
print("2. Fahrenhiet to Celcius")
print("3. Celcius to Kelvin")
print("4. Kelvin to Celcius")

choice = input("\nEnter your choice (1-4): ")

temperature = float(input("Enter temperature: "))

if choice == "1":
    result = (temperature * 9/5) + 32
    print("Temperature in Fahrenhiet:", result)

elif choice == "2":
    result = (temperature - 32) * 5/9
    print("Temperature in Celcius:", result)

elif choice == "3":
    result = temperature + 273.15
    print("Temperature in Kelvin:", result)

elif choice == "4":
    result = temperature - 273.15
    print("Temperature in Celcius:", result)

else:
    print("Invalid Choice!")