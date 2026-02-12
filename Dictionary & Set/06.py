a = {}
for i in range(4):
    key = input("Enter your name: ")
    value = input("Enter your language:")
    a[key] = value
print(a)

'''
if we have same key multiple times in a dictionary, then the last value will be assigned to that key.
In the above code, if we enter the same name multiple times, 
then the last language entered will be assigned to that name in the dictionary.

Because in dictionary, keys are unique and if we try to assign a value to an existing key, 
it will overwrite the previous value.

And if we enter same value for different keys, then it will not cause any issue.
Because values can be duplicated in a dictionary.

'''