# Open file.txt in read mode and create a file object
f = open("file.txt" , "r")

# Read the entire contents of the file
data = f.read()

# Display the file contents in the terminal
print(data)

# Close the file to release system resources
f.close()