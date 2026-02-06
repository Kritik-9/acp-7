print(ord('A'))
print(ord('a'))
print(chr(67))
print(chr(94))
chr = input("Enter a single character.")
if type(chr) is str and len(chr) == 1:
    print("Valid input")
    ascii_val = ord(chr)
    print(f"The ASCII value of said character is {ascii_val}.")
else:
    print("Only one character please.")