# List of words that should be censored in the text file.
words = ["Donkey" , "bad" , "ganda"]

# Open the file in read mode and store its entire contents in a variable.
with open("prob5.txt" , "r") as f:
    content = f.read()

# Replace every occurrence of each censored word with the same number of hash symbols.
for word in words:
    content = content.replace(word , "#" * len(word) )

# Open the file in write mode and save the censored content back to it.
with open("prob5.txt" , "w") as f:
    f.write(content)