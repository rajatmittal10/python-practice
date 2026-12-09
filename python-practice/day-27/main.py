import tkinter as tk
from tkinter import Button, Entry

# Create the main window
window = tk.Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)

# Create and place the label
my_label = tk.Label(text="Hello World", font=("Courier", 24, "bold"))
my_label.grid(column=1,row=1)
my_label.config(padx=50,pady=50)

# Function to run when button is clicked
def button_clicked():
    print("Button was clicked")
    new_text = input_box.get()  # Get text from input box
    my_label.config(text=new_text)  # Update label with new text

# Create and place the input field (Entry widget)
input_box = Entry(width=20)
input_box.grid(column=2,row=2)

# Create and place the button
button = Button(text="Click Me", command=button_clicked)
button.grid(column=3,row=3)
button=Button(text="punch Me",command=button_clicked)
button.grid(column=4,row=4)
# button.pack()
# Run the Tkinter event loop
window.mainloop()
