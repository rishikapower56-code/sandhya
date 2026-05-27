# Convert text (letters and numbers) to binary

text = input("Enter letters or numbers: ")

binary_result = []

for char in text:
    # Convert each character to ASCII value, then to binary
    binary_value = format(ord(char), '08b')
    binary_result.append(binary_value)

print("Binary values:")
print(' '.join(binary_result))