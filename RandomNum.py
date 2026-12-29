import tkinter as tk
import random
#from tkinter import tkk
counter = 0

def reveal():
    
    global counter

    if not entry.get().isdigit():
        resl.config(text="Please enter a valid number.")
        entry.delete(0, tk.END)
        count()
        return
    guess = int(entry.get())

    gama = random.randint(1, 100)
    
    if guess == gama:
        resl.config(text="You guessed it right!")
    
    elif guess > gama and guess <= 100:
            resl.config(text=f"Too high! The number was {gama}.")
    elif guess > gama and guess > 100:
                resl.config(text=f"Out of bounds! The number is {guess}.")
    else :
            resl.config(text=f"Too low! The number was {gama}.")
        
    entry.delete(0, tk.END)   
    resl.after(15000, lambda: resl.config(text=""))  
    count()

def count():
    global counter
    counter += 1  
    cnt2.config(text=f"{counter}")  

window = tk.Tk()

window.title("Random Number Game")

window.geometry("1920x1024")

window.configure(bg="#8DE324")

question = "Guess a number between 1 and 100."
info = tk.Label(window, text=question, font=("Arial", 24), bg="#8DE324",fg="#248DE3")
info.pack(side=tk.TOP, pady=20)

entry = tk.Entry(window, font=("Arial", 24), bg="#E3248D", fg="#248DE3")

entry.pack(side=tk.TOP, pady=50)
entry.bind("<Return>", lambda event: reveal())
butt = tk.Button(window, text="Reveal", font=("Arial", 24), bg="#248DE3", fg="#E3248D", command=lambda: reveal())
butt.pack(side=tk.TOP, pady=50)
resl = tk.Label(window, font=("Arial", 35), bg="#E3248D", fg="#248DE3")
resl.pack(side=tk.TOP, pady=70)

cnt2 = tk.Label(window, font=("sans-serif", 24), bg="#8DE324", fg="#248DE3")
cnt2.pack(side=tk.RIGHT, pady=20)

cnt = tk.Label(window,text="Attempts:", font=("sans-serif", 24), bg="#8DE324", fg="#248DE3")
cnt.pack(side=tk.RIGHT, pady=20)

window.mainloop()