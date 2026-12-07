with open("log.txt") as f:
    content = f.read()

if("python" in content):
    print("Yes Python is Present")

else:
    ("python is not present in the content")