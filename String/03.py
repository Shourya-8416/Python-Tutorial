str = "this is  a string with extra spaces  "
index = str.find("  ")
print(index)
str = str.replace("  ", " ").replace("with", "without")
print(str)