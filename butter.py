import tkinter as tk

#Create window

root=tk.Tk()
root.title("Butter - Desktop Dog")

transparent_color="#ff00ff"
root.configure(bg=transparent_color)
root.wm_attributes("-transparentcolor",transparent_color)
root.wm_attributes("-topmost",True)
root.overrideredirect(True)

screen_width=root.winfo_screenwidth()
screen_height=root.winfo_screenheight()

x=100
y=300

speed=3
frame=0
bouncing=0


dog=tk.Label(
    root,
    text="🐶",
    font=("Segoe UI Emoji",45),
    bg=transparent_color
)
dog.pack()

message=tk.Label(
    root,text="",
    font=("Arial",11,"bold"),
    bg=transparent_color,
    fg="white"
)
message.pack()

def pet(event):
    message.config(text="Woof!")
    dog.config(text="🐶")
    root.after(1000,happy_again)

def happy_again():
    dog.config(text="🐶")
    message.config(text="")

def walk():
    global x,speed,frame,bouncing
    x+=speed
    frame+=1

    if(x>=screen_width-110):
        speed-=3
    elif(x<=0):
        speed=3

    bouncing=3 if frame%2==0 else 0

    root.geometry(
        f"110x120+{x}+{y-bouncing}"
    )
    root.after(40,walk)

dog.bind("<Button-1>",pet)
root.bind("<Button-3>",lambda e:root.destroy())

walk()
root.mainloop()
