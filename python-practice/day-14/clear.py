from os import system, name

# define our clear function
def clear():
    if name == 'nt':     # for windows
        _ = system('cls')
