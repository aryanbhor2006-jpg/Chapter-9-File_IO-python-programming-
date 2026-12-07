# This function creates a multiplication table for the given number.
def generatetable(n):
    # Start with an empty string to store the table lines.
    table=""

    # Repeat 10 times, from 1 to 10, to calculate each multiplication.
    for i in range(1,11):
        table += f"{n} x {i} = {n*i}\n"

    # Create a separate text file inside the tables folder and write the table in it.
    with open(f"tables/table_{n}.txt" , "w")as f:
        f.write(table)


# Generate multiplication tables for numbers 1 through 20.
for i in range(1,21):
    generatetable(i)
    
      