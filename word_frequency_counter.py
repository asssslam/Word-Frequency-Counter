import string

text = input("Enter a sentence or short paragraph: ").strip()

if not text:
    print("No text was entered.")
else:
    normalized_text = text.lower().translate(str.maketrans("", "", string.punctuation))
    word_counts = {}

    for word in normalized_text.split():
        word_counts[word] = word_counts.get(word, 0) + 1

    for word, count in word_counts.items():
        print(f"{word}: {count}")
