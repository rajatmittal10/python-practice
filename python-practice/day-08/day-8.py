# def greet():
#     print("alice")
#     print("system")
#     print("bob")
# greet()
from operator import truediv

# function with inputs
# def greet_with_name(name):
#     print(f"what is your name: {name}")
#     print(f"how are you {name}?")
# greet_with_name("alice")

# more then 1 arguement
# def greet_with(name,location):
#     print(f"Hello {name}")
#     print(f"Are you from {location}?")
# positional arguement
# greet_with("Alice","London")
# keyword arguement
# greet_with(name="Alice",location="London")




# ceasor cypher project
alphabet=('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z')

# def encrypt(original_text,shift_mount):
#     cipher_text=""
#     for letter in original_text:
#      shifted_position= alphabet.index(letter)+shift_mount
#      shifted_position %=len(alphabet)
#      cipher_text+=alphabet[shifted_position]
#     print(f"your shifted amount will be:\n{cipher_text}")
# def decrypt(original_text,shift_mount):
#     output=""
#     for letter in original_text:
#      shifted_position = alphabet.index(letter)-shift_mount
#      shifted_position %=len(alphabet)
#      output+=alphabet[shifted_position]
#     print(f"your shifted amount:\n{output}")
# decrypt(original_text=text,shift_mount=shift)

def ceasar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    if encode_or_decode == "decode":
        shift_amount *= -1
    for letter in original_text:
        if letter in alphabet:
            shifted_position = (alphabet.index(letter) + shift_amount) % 26
            output_text += alphabet[shifted_position]
        else:
            output_text += letter
    print(f"Here is your result:\n{output_text}")


should_continue = True
while should_continue:
    direction = input("type 'encode' to encrypt and type 'decode' to decrypt:\n").lower()
    text = input("type your message:\n").lower()
    shift = int(input("shifting number:\n"))
    ceasar(original_text=text, shift_amount=shift, encode_or_decode=direction)

    restart = input("If you want to continue press 'yes' or if you don't want to continue press 'no':\n").lower()
    if restart == "no":
        should_continue = False
        print("goodbye")






# encrypt(original_text=text,shift_mount=shift)
