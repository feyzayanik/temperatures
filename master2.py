def celsius_to_fahrenheit(celsius):
    """Converts a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Converts a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9

def celsius_to_kelvin(celsius):
    """Converts a temperature from Celsius to Kelvin."""
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    """Converts a temperature from Kelvin to Celsius."""
    return kelvin - 273.15


continue_program = 'Y'

while continue_program == 'Y':
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")

    user_choice = int(input("Enter your choice (1-4): "))
    
    if user_choice < 1 or user_choice > 4:
        print("Invalid choice! Please enter a value between 1 and 4.")
        continue 
        
    temperature = float(input("Enter the temperature in degrees: "))

    if user_choice == 1:
        converted_temperature = celsius_to_fahrenheit(temperature)
    elif user_choice == 2:
        converted_temperature = fahrenheit_to_celsius(temperature)
    elif user_choice == 3:
        converted_temperature = celsius_to_kelvin(temperature)
    elif user_choice == 4:
        converted_temperature = kelvin_to_celsius(temperature)

    print(f"The converted temperature is: {converted_temperature:.2f}")
    
   
    while True:
        print("Do you want to make another conversion? Please select only (Y or N):")
        yourChoice = input("yourChoice: ").upper()
        
        if yourChoice in ["Y", "N"]:
            continue_program = yourChoice  
            print("\nTHE PROGRAM TERMINATED HERE. THANK YOU")
            break  
        else:
            print("Please enter only Y or N. Try again.")
