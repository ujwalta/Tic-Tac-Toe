import tkinter as tk
from tkinter import messagebox


def check_winner():
    global winner
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   
        [0, 3, 6], [1, 4, 7], [2, 5, 8],    
        [0, 4, 8], [2, 4, 6]               
    ]

    for combo in win_combos:
        if (
            buttons[combo[0]]["text"] ==
            buttons[combo[1]]["text"] ==
            buttons[combo[2]]["text"] != ""
        ):
            for i in combo:
                buttons[i].config(bg="green")
            messagebox.showinfo(
                "Tic-Tac-Toe",
                f"Player {buttons[combo[0]]['text']} wins!"
            )
            winner = True
            return

   
    if all(button["text"] != "" for button in buttons) and not winner:
        messagebox.showinfo("Tic-Tac-Toe", "It's a Draw!")
        winner = True


def button_click(index):
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player
        check_winner()
        if not winner:
            toggle_player()


def toggle_player():
    global current_player
    current_player = "O" if current_player == "X" else "X"
    status_label.config(text=f"Player {current_player}'s Turn")


def reset_game():
    global current_player, winner
    current_player = "X"
    winner = False
    status_label.config(text=f"Player {current_player}'s Turn")
    for button in buttons:
        button.config(text="", bg="SystemButtonFace")




root = tk.Tk()
root.title("Tic-Tac-Toe")
root.attributes("-topmost", True)  

buttons = []
current_player = "X"
winner = False

for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 24),
        width=6,
        height=2,
        command=lambda i=i: button_click(i)
    )
    btn.grid(row=i // 3, column=i % 3)
    buttons.append(btn)

status_label = tk.Label(
    root,
    text=f"Player {current_player}'s Turn",
    font=("Arial", 16)
)
status_label.grid(row=3, column=0, columnspan=3, pady=5)

reset_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 14),
    command=reset_game
)
reset_button.grid(row=4, column=0, columnspan=3, pady=5)

root.mainloop()
