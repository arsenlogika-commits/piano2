from customtkinter import *

window = CTk()
window.geometry("400x300")
window.title('First App')
window.configure(fg_color="yellow")

lbl = CTkLabel(window, width=400, height=150,
               text_color="blue", text="Hello Logika",
               font=('Arial', 20, 'bold'))
lbl.pack()

window.mainloop()
