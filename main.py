# Convert input into binary

text = input("Enter text or number: ")

print("Binary values:")

for char in text:
    binary = format(ord(char), '08b')
    print(f"{char} -> {binary}")