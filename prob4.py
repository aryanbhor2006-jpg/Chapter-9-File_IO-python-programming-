word = "Donkey"

with open("prob4.txt" , "r") as f:
    content = f.read()


contentNew = content.replace("Donkey" , "#####")

with open("prob4.txt" , "w") as f:
    f.write(contentNew)