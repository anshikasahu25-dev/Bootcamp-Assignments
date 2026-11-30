
# Homework - Finding the Longest Word

words = ["apple", "banana", "watermelon", "grapes", "orange"]

longest_word = max(words, key=lambda word: len(word))

print("List of words:", words)
print("Longest word:", longest_word)
print("Length:", len(longest_word))
