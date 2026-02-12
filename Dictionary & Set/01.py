hindi_dict = {
    "पुस्तक": "Book", 
    "कुत्ता": "Dog", 
    "बिल्ली": "Cat", 
    "सेब": "Apple", 
    "विद्यालय": "School"
}

# Ask the user for a word to look up 
word = input("Enter a Hindi word to look up: ")

# Look up the word in the dictionary
if word in hindi_dict:
    print(f"The English translation of '{word}' is: {hindi_dict[word]}")
else:
    print(f"Word '{word}' not found in the dictionary.")