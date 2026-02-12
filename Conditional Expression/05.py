name_list = ["Alice", "Bob", "Charlie", "David", "Eve"]

user_name = input("Enter your name: ")

if user_name in name_list:print(f"Welcome, {user_name}!")
else:print(f"Sorry, {user_name} is not in the list.")