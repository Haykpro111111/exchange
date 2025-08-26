import requests
import tkinter as tk
import threading
from PIL import ImageTk

api = "api_key"

dots_count = 0
stop_animation = False


def animate_wait():
    global dots_count
    if stop_animation:
        return

    result_text['text'] = "Wait" + ('.' * dots_count)
    dots_count += 1
    if dots_count == 4:
        dots_count = 0
    win.after(500, animate_wait)


def do():
    if from_entry.get() and to_entry.get() and amount_entry.get():
        global stop_animation
        stop_animation = False
        animate_wait()
        threading.Thread(target=fetch_rate).start()
    else:
        result_text['text'] = "Please fill in all fields"


def fetch_rate():
    global stop_animation
    response = requests.get(f"https://v6.exchangerate-api.com/v6/{api}/latest/{from_entry.get()}")
    data = response.json()
    if data['result'] == "success":
        res = data['conversion_rates'][to_entry.get()] * float(amount_entry.get())
        stop_animation = True
        result_text['text'] = res
    else:
        stop_animation = True
        result_text['text'] = "Error API"


win = tk.Tk()
win.title("Exchange")
win.geometry("400x450")
icon = ImageTk.PhotoImage(file="exchange_photo.png")
win.iconphoto(True, icon)
win.resizable(False, False)

exchange_text = tk.Label(win, text="Exchange", font=("Arial", 25, "bold"), pady=10)
exchange_text.pack()

from_text = tk.Label(win, text="From:", font=("Arial", 20, "bold"), pady=10)
from_text.pack()
from_entry = tk.Entry(win, font=("Arial", 20, "bold"))
from_entry.pack(padx=80)

to_text = tk.Label(win, text="To:", font=("Arial", 20, "bold"), pady=10)
to_text.pack()
to_entry = tk.Entry(win, font=("Arial", 20, "bold"))
to_entry.pack(padx=80)

amount_text = tk.Label(win, text="Amount:", font=("Arial", 20, "bold"), pady=10)
amount_text.pack()
amount_entry = tk.Entry(win, font=("Arial", 20, "bold"))
amount_entry.pack(padx=80)

button_submit = tk.Button(win, text="Submit", font=("Arial", 20, "bold"), command=do)
button_submit.pack(padx=80, pady=10)

result_text = tk.Label(win, text="", font=("Arial", 20, "bold"), pady=10)
result_text.pack()

win.mainloop()
