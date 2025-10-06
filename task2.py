#1
#Taking input from the user to write the file
text_to_write = input("Enter text to write to the file: ")
with open ("output.txt", "w") as textfile:
    textfile.write(text_to_write + "\n")
    print("Data successfully written to output.txt.\n")


#2 
# Taking input and appending to same file
text_to_append = input("Enter additional text to append: ")
with open ("output.txt", "a") as textfile:
    textfile.write(text_to_append + "\n")
print("Data successfully appended.\n")


#3 
# Reading and displaying the final content
print("Final content of output.txt:")
with open ("output.txt", "r") as textfile:
    content = textfile.read()
    print(content)