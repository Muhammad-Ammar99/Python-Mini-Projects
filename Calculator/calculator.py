import tkinter as tk
from tkinter import ttk

root=tk.Tk()

win_width = 300
win_height = 350

root.title("Calculator")
root.resizable(False,False)
root.geometry(f"{win_height}x{win_height}+500+200")

input_value = tk.StringVar()

def get_frame():
    frame = tk.Frame(width=win_width)
    
    frame["bg"]="black"
    frame["padx"]=2
    frame["borderwidth"]=5
    frame["relief"]="sunken"   
    
    return frame


def get_input_area():
    
    input_frame = get_frame()
    input_frame.pack(padx=5,pady=5)

    
    text_entry = tk.Entry(
        input_frame,
        width=win_width,
        justify=tk.RIGHT,
        font="Calibri 30",
        bg="white",
        fg="black",
        textvariable=input_value
    )
    text_entry.focus()               
    text_entry.pack(ipadx=5,ipady=5)

    return input_frame

def get_button_frame():
    button_frame = get_frame()
    button_frame.pack(padx=5,fill="both",expand=True)
    button_frame["bg"]="red"
    button_frame["padx"]=2
    button_frame["borderwidth"]=5
    button_frame["relief"]="sunken"   
    
    return button_frame


def get_button(parent_frame,text,command):
    
    button=tk.Button(
        parent_frame,
        text=text,
        command=command,
        font="Calibri 18"
    )
    
    return button

def button_click(btn_value):
    input_value.set(f"{input_value.get()}{btn_value}") 

def button_Clear():
    input_value.set("")

def button_equal():
    input_value.set(eval(input_value.get()))

def get_button_area():
    button_input_frame = get_button_frame()
    button_input_frame.pack(padx=5,fill="both",expand=True)
    
    button_input_frame.columnconfigure(0,weight=1)
    button_input_frame.columnconfigure(1,weight=1)
    button_input_frame.columnconfigure(2,weight=1)
    button_input_frame.columnconfigure(3,weight=1)
    button_input_frame.rowconfigure(0,weight=1)
    button_input_frame.rowconfigure(1,weight=1)
    button_input_frame.rowconfigure(2,weight=1)
    button_input_frame.rowconfigure(3,weight=1)
    button_input_frame.rowconfigure(4,weight=1)
    
    
    buttons = [
        {"text" : "Clear", "command" : button_Clear  , "column" : 0, "row" : 0, "columnspan" : 3 },
        {"text" : "/", "command" : lambda : button_click("/"), "column" : 3, "row" : 0, "columnspan" : 1 },
        {"text" : "7", "command" : lambda : button_click("7"), "column" : 0, "row" : 1, "columnspan" : 1 },
        {"text" : "8", "command" : lambda : button_click("8"), "column" : 1, "row" : 1, "columnspan" : 1 },
        {"text" : "9", "command" : lambda : button_click("9"), "column" : 2, "row" : 1, "columnspan" : 1 },
        {"text" : "+", "command" : lambda : button_click("+"), "column" : 3, "row" : 1, "columnspan" : 1 },
        {"text" : "4", "command" : lambda : button_click("4"), "column" : 0, "row" : 2, "columnspan" : 1 },
        {"text" : "5", "command" : lambda : button_click("5"), "column" : 1, "row" : 2, "columnspan" : 1 },
        {"text" : "6", "command" : lambda : button_click("6"), "column" : 2, "row" : 2, "columnspan" : 1 },
        {"text" : "*", "command" : lambda : button_click("*"), "column" : 3, "row" : 2, "columnspan" : 1 },
        {"text" : "1", "command" : lambda : button_click("1"), "column" : 0, "row" : 3, "columnspan" : 1 },
        {"text" : "2", "command" :lambda : button_click("2"), "column" : 1, "row" : 3, "columnspan" : 1 },
        {"text" : "3", "command" : lambda : button_click("3"), "column" : 2, "row" : 3, "columnspan" : 1 },
        {"text" : "-", "command" : lambda : button_click("-"), "column" : 3, "row" : 3, "columnspan" : 1 },
        {"text" : "0", "command" : lambda : button_click("0"), "column" : 0, "row" : 4, "columnspan" : 1 },
        {"text" : "00", "command" :lambda : button_click("00"), "column" : 1, "row" : 4, "columnspan" : 1},
        {"text" : ".", "command" : lambda : button_click("."), "column" : 2, "row" : 4, "columnspan" : 1 },
        {"text" : "=", "command" : button_equal, "column" : 3, "row" : 4, "columnspan" : 1 },
        
    ]
    
    for button in buttons:
        get_button(button_input_frame, button["text"], command=button["command"]).grid(
            column=button["column"],
            row=button["row"],
            columnspan=button["columnspan"],
            sticky=tk.NSEW,
        )


    return button_input_frame




def calculator():
   get_input_area()
   get_button_area()

if __name__ == "__main__":
    calculator()
    root.mainloop()
