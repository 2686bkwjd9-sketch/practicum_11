def sort_string(s):
    """Return a string with its characters
    sorted in alphabetical order."""
    
    char_list = list(s)
    char_list.sort()
    sorted_s = ''.join(char_list)
    
    return sorted_s

text = input("Введите строку: ")
result = sort_string(text)
print(result)
