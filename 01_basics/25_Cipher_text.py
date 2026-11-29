What_to_do = input("Enter encrypt for encryption or typr decrypt for decryption of the message\n")
text = input("Enter the message : \n")
key = int(input("Enter the shift key u want to : \n"))

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
'u', 'v', 'w', 'x', 'y', 'z']

#cipher_text = ""
def encryption(plain_text,shift_key):
    cipher_text = ""
    for char in plain_text:
      position =  alphabet.index(char)
      new_position = (position + shift_key)%26
      cipher_text = cipher_text + alphabet[new_position]
    print(f"The encrypted text is :  {cipher_text}")
      
def decryption(plain_text,shift_key):
    decoded_text = ""
    for char in plain_text:
      position =  alphabet.index(char)
      new_position = (position - shift_key)%26
      decoded_text = decoded_text + alphabet[new_position]
    print(f"The encrypted text is :  {decoded_text}")
    


if What_to_do == "encrypt":
    encryption(plain_text=text,shift_key=key)
elif What_to_do == "decrypt":
    decryption(plain_text=text,shift_key=key)
else : 
    print(f"You have entered a wrong value")