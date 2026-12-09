# scores=(120,140,145,160,150,190,500,122)
# max_score=0
# for score in scores:
    # if score > max_score:
        # max_score=score
    
# print(max_score)

# range function
# total=0
# for number in range(1,101):
#    total+=number
#    print(total)
import random
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

numbers=['1','2','3','4','5']
symbols=['*','#','$','!']
print("Welcome to the password generator ")
nr_letters=int(input("Write the no of letters: "))
nr_numbers=int(input("Write the  numbers you want in password: "))
nr_symbols=int(input("Write the no of symbols you wants: "))
# "easy level"
# password=""
# for char in range(1,nr_letters+1):
#     password+=random.choice(letters)

# for char in range(1,nr_numbers+1):
 
#     password+=random.choice(numbers)
# for char in range(1,nr_symbols+1):
#     password+=random.choice(symbols)
#     print(password)
# "hard level"
passwd=[]
for char in range(1,nr_letters+1):
    passwd.append(random.choice(letters))

for char in range(1,nr_numbers+1):
    passwd.append(random.choice(numbers))

for char in range(1,nr_symbols+1):
    passwd.append(random.choice(symbols))

random.shuffle(passwd)
# print(password)

password_word = ''

for i in passwd:
    password_word+= i

print(f"Your Password is {password_word}")