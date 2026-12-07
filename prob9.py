with open("new.txt" , "r") as f:
    content1 = f.read()


with open("poem.txt" , "r") as f:
    content2 = f.read()

if(content1 == content2):
    print("This Files are identical")

else:
    print("This files are not identical")