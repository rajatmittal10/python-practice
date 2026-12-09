try:
    file=open("a_file.txt")
    a_dictonary={"key":"value"}
    print(a_dictonary["dabdbaj"])
except FileNotFoundError:
    file=open("a_file.txt","w")
    file.write("something")
except KeyError as error_message:
    print(f"the error is {error_message}")
else:
    content=file.read()
    print(content)
finally:
    file.close()
    print("file was closed")

