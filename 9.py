from collections import Counter
import string

text = input().lower()
for p in string.punctuation:
    text = text.replace(p, "")

for w, _ in Counter(text.split()).most_common():
    print(w)
