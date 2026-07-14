class SubstitutionCipher:
    def __init__(self, key):
        self.forward = {}
        self.backward = {}
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for i in range(26):
            self.forward[alphabet[i]] = key[i]
            self.backward[key[i]] = alphabet[i]

    def encrypt(self, text):
        result = ""
        for ch in text:
            if ch.isupper():
                result += self.forward[ch]
            else:
                result += ch
        return result

    def decrypt(self, text):
        result = ""
        for ch in text:
            if ch.isupper():
                result += self.backward[ch]
            else:
                result += ch
        return result


class CaesarCipher(SubstitutionCipher):
    def __init__(self, shift):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        key = alphabet[shift:] + alphabet[:shift]
        super().__init__(key)


shift = int(input("Enter the shift value: "))
cipher = CaesarCipher(shift)
message = input("Enter the message: ")
encrypted = cipher.encrypt(message)
print("Encrypted:", encrypted)
decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted)