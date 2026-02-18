def remove_and_strip(word_list, target_word):
    """
    Removes the target_word from word_list and strips whitespace from each element.
    
    Args:
        word_list (list): List of strings.
        target_word (str): Word to remove.
    
    Returns:
        list: A new list with target_word removed and all elements stripped.
    """
    return [word.strip() for word in word_list if word.strip() != target_word]
words = ["  apple ", "banana", "  cherry ", "banana  ", "  grape "]
result = remove_and_strip(words, "banana")
print(result)  
# Output: ['apple', 'cherry', 'grape']
