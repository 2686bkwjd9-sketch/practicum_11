sentence = input()

for sign in ".,!?;:":
    sentence = sentence.replace(sign, "")

words = sentence.split()

unique_words = []

for word in words:
    if word not in unique_words:
        unique_words.append(word)
        
print(unique_words)
