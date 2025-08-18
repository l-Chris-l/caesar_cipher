def decrypt(message, shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    decrypted_message = ''
    for letter in message:
        if not letter.isalpha(): decrypted_message += letter

        else:
            index = alphabet.find(letter.lower())
            index = (index - shift) % 26
            shifted_letter = alphabet[index]

            if letter.isupper(): 
                shifted_letter = shifted_letter.upper()
            decrypted_message += shifted_letter
    return decrypted_message