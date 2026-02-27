import random
import string


chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

#print(f"chars ${chars}")
#print(key)

random.shuffle(key)


#Encrypt
plain_text = input("Enter a message to encrypt : ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]


print(f"Original Message : {plain_text}")
print(f"encrypted message: { cipher_text}")




#Decrypt
plain_text = input("Enter a message to Dencrypt : ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"Decrypted message: { cipher_text}")
print(f"Original Message : {plain_text}")
