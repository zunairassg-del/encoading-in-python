alpha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
         'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def encryption(direction, shift, text):
    ciphertext= ""

    for letter in text:
        if letter in alpha:
            old_index = alpha.index(letter)

            if direction == "encode":
                new_position = (old_index + shift) % 26
            else:
                new_position = (old_index - shift) % 26

            ciphertext += alpha[new_position]
        else:
            ciphertext += letter  

    if direction == "encode":
        print("Your encoded string is:", ciphertext)
    else:
        print("Your decoded string is:", ciphertext)



plainText = input("Enter your text to encode or decode: ").lower()
amountShift = int(input("Enter your amount of shift: "))
whattodo = input("What you want to do encode or decode: ").lower()


if whattodo == "encode" or whattodo == "decode":
    encryption(whattodo, amountShift, plainText)
else:
    print("Invalid Choice")