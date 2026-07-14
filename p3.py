def caesar_cipher(text,shift):
    result =""
    for ch in text:
        if ch.isUpper():
            result+=chr((ord(ch)-ord('A')+shift)%26+ord('A'))
        elif ch.isLower():
            result+=chr((ord(ch)-ord('a')+shift)%26+ord('a'))
        else:
            result+=ch

    return result

text = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

encrypted = caesar_cipher(text, shift)
print("Encrypted message:", encrypted)