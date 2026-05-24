import tkinter as tk

def set_title(row, column):
    global current_player
    
    if game_over:
        return
    
    if board[row][column]["text"] != "":
        return
    
    board[row][column]["text"] = current_player
    
    if current_player == player_y:
        current_player = player_X
    else:
        current_player = player_y
    
    label["text"] = current_player + "'s Turn"

    check_winner()
    
def check_winner():
    global turn, game_over
    
    turn += 1
    
    for row in range(3):
        if board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"] and board[row][0]["text"] != "":
            label.config(text=board[row][0]["text"] + " is the winner!", foreground=yellow)
            for column in range(3):
                board[row][column].config(foreground=yellow, background=grey)
            game_over = True
            return
    
    for column in range(3):
        if board[0][column]["text"] == board[1][column]["text"] == board[2][column]["text"] and board[0][column]["text"] != "":
            label.config(text=board[0][column]["text"] + " is the winner!", foreground=yellow)
            for row in range(3):
                board[row][column].config(foreground=yellow, background=grey)
            game_over = True
            return
        
    if board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"] and board[0][0]["text"] != "":
        label.config(text=board[0][0]["text"] + " is the winner!", foreground=yellow)
        for i in range(3):
            board[i][i].config(foreground=yellow, background=grey)
        game_over = True
        return
    
    if board[0][2]["text"] == board[1][1]["text"] == board[2][0]["text"] and board[0][2]["text"] != "":
        label.config(text=board[0][2]["text"] + " is the winner!", foreground=yellow)
        for i in range(3):
            board[i][2-i].config(foreground=yellow, background=grey)
        game_over = True
        return
    
    if turn == 9:
        label.config(text="It's a tie!", foreground=grey)
        game_over = True
        
def new_game():
    global current_player, turn, game_over
    
    turn = 0
    game_over = False
    label.config(text=current_player + "'s Turn", foreground=grey)
    for row in range(3):
        for column in range(3):
            board[row][column].config(text="", foreground=red, background=grey)

# Game setup

player_X = "X"
player_y = "Y"
current_player = player_X

turn = 0
game_over = False

board = [[0, 0, 0],
         [0, 0, 0],
         [0, 0, 0]]

yellow = "#fcba03"
red = "#fc0303"
blue = "#030ffc"
black = "#000000"
grey = "#999999"
white = "#ffffff"

# Window setup

window = tk.Tk()
window.title("Tic Tac Toe")
window.resizable(True, True)

frame = tk.Frame(window)
label = tk.Label(frame, text=player_X + "'s Turn", font=("Consolas", 20, "bold", "underline"), background=black, foreground=grey)
label.grid(row=0, column=0, columnspan=3, sticky="we")

for row in range(3):
    for column in range(3):
        board[row][column] = tk.Button(frame, text="", font=("Consolas", 50, "bold"),
                                       background=grey, foreground=red, width=4, height=1,
                                       command=lambda row=row, column=column: set_title(row, column))
        board[row][column].grid(row=row + 1, column=column)

button = tk.Button(frame, text="Restart", font=("Consolas", 20, "bold"), background=grey,
                   foreground=white, command=new_game)
button.grid(row=4, column=0, columnspan=3, sticky="we")

frame.pack()

# Window Center
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()
