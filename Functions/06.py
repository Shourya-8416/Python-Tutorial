inches = int(input("Enter the number of inches: "))

def inches_to_centimeters(inches):
    centimeters = inches * 2.54
    return centimeters  
print("The length in centimeters is: ", inches_to_centimeters(inches))