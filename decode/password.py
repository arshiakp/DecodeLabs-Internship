import secrets
import string
import math

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password_list = []
for i in range(length):
    password_list.append(secrets.choice(characters))

password = ''.join(password_list)

entropy = length * math.log2(len(characters))

print("Generated Password:", password)
print("Entropy:", round(entropy, 2), "bits")

if entropy >= 80:
    print("Security: STRONG")
else:
    print("Security: WEAK - increase length")
    