# Program to detect spam comments

# Taking input
comment = input("Enter your comment: ")

# List of spam keywords
spam_keywords = ["Make a lot of money", "buy now", "subscribe this", "click this"]

# Check for spam
if any(keyword.lower() in comment.lower() for keyword in spam_keywords):
    print("Spam")
else:
    print("Not Spam")
