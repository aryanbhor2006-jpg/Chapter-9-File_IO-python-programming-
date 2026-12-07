#to find line no of prob 6 where python is present


with open("log.txt") as f:
    lines = f.readlines()

lineno = 1
for line in lines:
    if("python" in line):
        print(f"Yes Python is Present. line no = {lineno}")
        break
    lineno +=1

else:
    ("python is not present in the line")