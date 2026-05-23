from cipher.caesar.alphabet import ALPHABET

def encrypt(plain_text, key):
    cipher_text = ""
    for char in plain_text:
        if char.upper() in ALPHABET:
            is_lower = char.islower()
            old_index = ALPHABET.index(char.upper())
            new_index = (old_index + key) % 26
            new_char = ALPHABET[new_index]
            cipher_text += new_char.lower() if is_lower else new_char
        else:
            cipher_text += char
    return cipher_text

def decrypt(cipher_text, key):
    return encrypt(cipher_text, -key)