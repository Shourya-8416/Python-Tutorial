# Create a tuple
t = (10, 20, 30, 40)

print("Original tuple:", t)

# Try to change an element
try:
    t[1] = 99   # This will raise an error
except TypeError as e:
    print("Error:", e)
