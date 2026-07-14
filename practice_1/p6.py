import random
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


class RandomCipher(SubstitutionCipher):
    def __init__(self):
        alphabet = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        random.shuffle(alphabet)
        key = "".join(alphabet)
        super().__init__(key)
        self.key = key

cipher = RandomCipher()
print("Random Key:", cipher.key)
message = input("Enter the message: ")
encrypted = cipher.encrypt(message)
print("Encrypted:", encrypted)
decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted)