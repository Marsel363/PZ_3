class CaesarCipherDescriptor:
    def __init__(self, shift):
        self.shift = shift
        self.alphabet = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЫЭЮЯ'

    def __get__(self, instance, owner):
        return instance._text

    def __set__(self, instance, value):
        instance._text = self.encrypt(value)

    def encrypt(self, text):
        result = []
        for char in text.upper():
            if char in self.alphabet:
                shift = self.shift
                start = self.alphabet.index(char)
                result.append(self.alphabet[(start + shift) % len(self.alphabet)])
            else:
                result.append(char)
        return ''.join(result)

    def decrypt(self, text):
        result = []
        for char in text.upper():
            if char in self.alphabet:
                shift = -self.shift
                start = self.alphabet.index(char)
                result.append(self.alphabet[(start + shift) % len(self.alphabet)])
            else:
                result.append(char)
        return ''.join(result)


class Message:
    encrypted_text = CaesarCipherDescriptor(3)

    def __init__(self, text):
        self._text = text


def main():
    message = Message("С новым годом!")
    print("Текст для шифрования:", message._text)

    message.encrypted_text = message._text
    print("Зашифрованный текст:", message.encrypted_text)

    decrypted_text = CaesarCipherDescriptor(3).decrypt(message.encrypted_text)
    print("Дешифрованный текст:", decrypted_text)


if __name__ == "__main__":
    main()