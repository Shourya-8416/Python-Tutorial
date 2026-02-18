celcius = float(input("Enter the temperature in Celcius: "))

def celcius_to_fahrenheit(celcius):
    fahrenheit = (celcius * 9/5) + 32
    return fahrenheit
print("The temperature in Fahrenheit is: ", celcius_to_fahrenheit(celcius))