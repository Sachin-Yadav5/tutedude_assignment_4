#1
# Writing a line in a file sample.txt
with open('sample.txt', 'w') as sample1:
    sample1.writelines([
        "This is a sample text file.\n",
        "It contains multiple lines"
    ])



#2
#reading lines from a file sample.txt
try:
    with open('sample.txt', 'r') as sample1:
        print("Reading file content:\n")
        lines = sample1.readlines()
        for i, line in enumerate(lines, start=1):
            print(f"Line {i}: {line.strip()}")
except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")

