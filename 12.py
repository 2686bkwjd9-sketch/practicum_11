holes = "abdegopq"

def count_letters(text):
    """function for counting letters with and without holes"""
    
    with_holes = 0
    without_holes = 0

    for ch in text:
        if ch == " ":
            continue
        
        if ch in holes:
            with_holes += 1
        else:
            without_holes += 1

    return with_holes, without_holes

def words_with_holes(text):
    """word search function with 2+ holes"""
    
    result = []
    words = text.split()

    for word in words:
        count = 0
        
        for ch in word:
            if ch in holes:
                count += 1
        
        if count >= 2:
            result.append(word)

    return result

text = input()

a, b = count_letters(text)

print(a, b)

lst = words_with_holes(text)

print(lst)
