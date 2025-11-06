# Algorithm: Analyze a sentence

# Initialize counters
length = 0
words = 1        # starts at 1 because the last word won't be followed by a space
vowels = 0

# Read the sentence from the user
sentence = input("Enter a sentence ending with a point: ")

# Process each character
for char in sentence:
    length += 1
    
    # Count vowels
    if char.lower() in "aeiou":
        vowels += 1
    
    # Count words
    if char == " ":
        words += 1
    
    # Stop counting when we reach the period
    if char == ".":
        break

# Display the results
print("Length of the sentence:", length)
print("Number of words:", words)
print("Number of vowels:", vowels)
