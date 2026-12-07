f = open("file.txt")

# Read all remaining lines at once and store them in a list.
lines = f.readlines()
print(lines , type(lines))


# Read and print individual lines from the file.
line1 = f.readline()
print(line1 , type(line1))

line2 = f.readline()
print(line2 , type(line2))

line3 = f.readline()
print(line1 , type(line3))

line4 = f.readline()
print(line4 , type(line4))

line5 = f.readline()
print(line5 , type(line5))

# readline() returns an empty string when the end of the file is reached.
line6 = f.readline()
print(line6 == "")


# Continuously read and print lines until the end of the file is reached.
line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()


f.close()