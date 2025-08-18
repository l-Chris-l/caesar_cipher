from encrypt import encrypt
from decrypt import decrypt

def get_shift():
    while True:
        try: shift = int(input('Shift Key: ')); return shift
        except ValueError: print('Please identify a numerial shift key')


def main():
    print('Welcome to the Caesar Cipher Progam')
    while True:
        ask_user = input('Do you want to encrypt, decrypt, or quit? ').lower()
        if ask_user == 'encrypt':
            message = input('Enter your message: ')
            shift = get_shift()
            print('Encrypted message: ', encrypt(message,shift))

        elif ask_user == 'decrypt':
            message = input('Enter your message: ')
            shift = get_shift()
            print('Decrypted message: ', decrypt(message,shift))
        
        elif ask_user == 'quit':
            print('Goodbye')
            break

        else: print("Invalid input. Please type 'encrypt', 'decrypt', or 'quit'.")

if __name__ == '__main__':
    main()