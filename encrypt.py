def encrypt(message, shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    encrypted_message = ''
    for letter in message:
        if not letter.isalpha():
            encrypted_message += letter
        else:
            index = alphabet.find(letter.lower())
            index = (index + shift) % 26
            shifted_letter = alphabet[index]
            if letter.isupper():
                shifted_letter = shifted_letter.upper()
            encrypted_message += shifted_letter
    return encrypted_message