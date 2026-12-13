#imporinting library
from tkinter import*
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()
window.title('My Photo Abulm')
window.geometry('400x580')

#ADDING 
title= Label(window,text='My Photo Abulm', fg='white',bg='purple', width= 40)

title.pack(pady=10)
img_file = Image.open('unnamed.jpg')
img_file = img_file.resize((300, 180))
photo = ImageTk.PhotoImage(img_file)
pic = Label(window,image=photo)
pic.pack(pady=5)

#Creating a fuction to show a mesage box
def show_message():
    messagebox.showinfo('Great!', 'You clicked a photo!')

msg_btn = Button(window, text = 'Click to react', bg='blue', fg='white', command=show_message)
msg_btn.pack(pady=5)

#Creating a function to open a new window
def show_deatils():
    top= Toplevel()
    top.title('Photo Deatils')
    top.geometry('200x120')
    info = Label(top, text='A Ghanaian buliding to show history of Ghana')
    info.pack(pady=10)
    place = Label (top, text ='From: Ghana')
    place.pack()
    top.mainloop()

deatils_btn = Button(window, text='See Deatils', bg='green', fg='white', command=show_deatils)
deatils_btn.pack(pady=5)

     #RUN THE MAIN LOOP
window.mainloop()