from customtkinter import *

window = CTk()
window.geometry("400x400")
window.title('Task2')
window.configure(fg_color="yellow")

txtbox = CTkTextbox(window, width=380, height=280)
txtbox.pack(pady=10)

entr = CTkEntry(window, width=380)
entr.pack(pady=10)

btn = CTkButton(window, width=380, text="Клік")
btn.pack()

window.mainloop()
