# Step 1: Take user input and write to the file
data = input("Enter text to write to the file: ")

with open("output.txt", "w") as file:
    file.write(data + "\n")

# Step 2: Append additional data
extra_data = input("Enter additional text to append to the file: ")

with open("output.txt", "a") as file:
    file.write(extra_data + "\n")

# Step 3: Read and display the final content
print("\nFinal content of the file:\n")

with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())
