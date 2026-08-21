#Import some libraries[collection of many modules,multiple python files etc] and tkinter
import time
import tkinter as tk
root=tk.Tk()
root.title("Standard Digital Clock")
def currentTime():
    #find current time and display on the clock
    #update the timr in every 1000 milliseconds
    string=time.strftime('%H:%M:%S %p \n %D')
    label.config(text=string)
    label.after(1000,currentTime)

label=tk.Label(
    root,
    font=("callibri",60,"bold"),
    background="yellow",
    foreground="black"
)

label.pack(anchor="center")

currentTime()
root.mainloop()