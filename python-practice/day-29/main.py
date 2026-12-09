from tkinter import *
from tkinter import messagebox
import random
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = [
        'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
        'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
    ]
    numbers = ['1', '2', '3', '4', '5']
    symbols = ['*', '#', '$', '!']

    nr_letters = 6
    nr_numbers = 2
    nr_symbols = 2

    passwd_letters = [random.choice(letters) for _ in range(nr_letters)]
    passwd_numbers = [random.choice(numbers) for _ in range(nr_numbers)]
    passwd_symbols = [random.choice(symbols) for _ in range(nr_symbols)]

    passwd_list = passwd_letters + passwd_numbers + passwd_symbols
    random.shuffle(passwd_list)

    password_word = ''.join(passwd_list)

    password_entry.delete(0, END)
    password_entry.insert(0, password_word)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data={
        website :{
            "email":email,
            "password":password
        }
    }

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Hey, you missed something. Please fill all fields.")
    else:
        is_ok = messagebox.askokcancel(
            title=website,
            message=f"These are the details entered:\nWebsite: {website}\nEmail: {email}\nPassword: {password}\nSave it?"
        )
        if is_ok:

            try:
                with open("data.json", "r") as data_file:
                    # Load existing data
                    data = json.load(data_file)

            except FileNotFoundError:
                # File doesn't exist, so create it and write new_data
                with open("data.json", "w") as data_file:
                    json.dump(new_data, data_file, indent=4)

            else:
                # File exists, so update it with new_data
                data.update(new_data)
                with open("data.json", "w") as data_file:
                    json.dump(data, data_file, indent=4)
            finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)
def find_password():
    website = website_entry.get()
    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No data file found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Not found", message=f"No details found for '{website}'")







# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)

# Logo
canvas = Canvas(width=200, height=200, highlightthickness=0)
lock_image = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=lock_image)
canvas.grid(column=1, row=0)

# Labels
website_label = Label(text="Website:")
website_label.grid(row=1, column=0)

email_label = Label(text="Email:")
email_label.grid(row=2, column=0)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

# Entry fields
website_entry = Entry(width=35)
website_entry.grid(row=1, column=1)
website_entry.focus()

email_entry = Entry(width=35)
email_entry.grid(row=2, column=1)
email_entry.insert(0, "your_email@example.com")  # Optional default email

password_entry = Entry(width=21)
password_entry.grid(row=3, column=1)

# Buttons
generate_password_button = Button(text="Generate Password", command=generate_password)
generate_password_button.grid(row=3, column=2)

add_button = Button(text="Add", width=35, command=save)
add_button.grid(row=4, column=1, columnspan=2)

search_button = Button(text="Search",width=13,command=find_password)
search_button.grid(row=1,column=2)

window.mainloop()
