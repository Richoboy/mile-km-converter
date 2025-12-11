from tkinter import *

window = Tk()
window.title("Mile to km converter.")
#window.minsize(width=400,height=400)

def button_clicked():
    new_text = input_entry.get()
    #Convert mile to km using the formula: 1 mile = 1.609km
    value_label.config(text=float(new_text) * 1.609)

#Entry
input_entry = Entry(width=10)
input_entry.grid(row=0, column=1)

#Label
#nil_label = Label(text="NIL")
#nil_label.grid(row=0, column=0)
mile_label = Label(text="Miles", font=("Arial", 10, "normal"))
mile_label.grid(row=0, column=2)
equal_label = Label(text="is equal to", font=("Arial", 10, "normal"))
equal_label.grid(row=1, column=0)
value_label = Label(text='0', font=("Arial", 10, "normal"))
value_label.grid(row=1, column=1)
km_label = Label(text="Km", font=("Arial", 10, "normal"))
km_label.grid(row=1, column=2)

#Button
button = Button(text="Calculate", command=button_clicked)
button.grid(row=3, column=1)


window.mainloop()