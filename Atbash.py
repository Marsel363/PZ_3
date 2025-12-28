class AtbashCipherDescriptor:
    def __get__(self, instance, owner):
        return instance._text

    def __set__(self, instance, value):
        instance._text = self.encrypt(value)

    def encrypt(self, text):
        result = []
        alphabet = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЫЭЮЯ'
        for char in text.upper():
            if char in alphabet:
                start = alphabet.index(char)
                result.append(alphabet[len(alphabet) - 1 - start])
            else:
                result.append(char)
        return ''.join(result)

    def decrypt(self, text):
        return self.encrypt(text)


class Message:
    encrypted_text = AtbashCipherDescriptor()

    def __init__(self, text):
        self._text = text


def main():
    message = Message("С новым годом!")
    print("Текст для шифрования:", message._text)

    message.encrypted_text = message._text
    print("Зашифрованный текст:", message.encrypted_text)

    decrypted_text = AtbashCipherDescriptor().decrypt(message.encrypted_text)
    print("Дешифрованный текст:", decrypted_text)


if __name__ == "__main__":
    main()
