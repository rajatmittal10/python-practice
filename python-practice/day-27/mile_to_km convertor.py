from tkinter import *
window=Tk()
def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.609
    km_result_label.config(text=f"{km}")

window.title("Miles to KM convertor")
window.config(padx=25,pady=25)

miles_input=Entry(width=7)
miles_input.grid(column=1,row=0)


my_label=Label(text="Miles")
my_label.grid(column=2,row=0)

is_equal_label=Label(text="is equal to")
is_equal_label.grid(column=0,row=1)

km_result_label=Label(text="0")
km_result_label.grid(column=1,row=1)

km_label=Label(text="KM")
km_label.grid(column=2,row=1)

calculate_button=Button(text="calculate",command=miles_to_km)
calculate_button.grid(column=1,row=2)


window.mainloop()