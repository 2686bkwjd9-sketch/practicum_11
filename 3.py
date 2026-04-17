sentence = input()

for sign in ".,!?;:":
    while sign in sentence:
        sentence = sentence.replace(sign, "")

words = sentence.split()

print(words)
