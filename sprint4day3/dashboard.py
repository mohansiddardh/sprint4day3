import customtkinter as ctk
import psutil
import pygetwindow as gw
import threading
import time

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("1400x800")

title = ctk.CTkLabel(
    app,
    text="BCI Desktop Automation Dashboard",
    font=("Arial", 28, "bold")
)
title.pack(pady=10)

main = ctk.CTkFrame(app)
main.pack(fill="both", expand=True)

process_box = ctk.CTkTextbox(main)
process_box.pack(side="left", fill="both", expand=True)

window_box = ctk.CTkTextbox(main)
window_box.pack(side="left", fill="both", expand=True)

log_box = ctk.CTkTextbox(main)
log_box.pack(side="right", fill="both", expand=True)

def refresh():

    while True:

        try:

            process_box.delete("1.0", "end")

            for p in psutil.process_iter(["name"]):
                process_box.insert(
                    "end",
                    f"{p.info['name']}\n"
                )

            window_box.delete("1.0", "end")

            for w in gw.getAllTitles():

                if w.strip():

                    window_box.insert(
                        "end",
                        f"{w}\n"
                    )

            try:

                with open(
                    "command_history.log",
                    "r"
                ) as f:

                    data = f.read()

                log_box.delete(
                    "1.0",
                    "end"
                )

                log_box.insert(
                    "end",
                    data
                )

            except:
                pass

        except:
            pass

        time.sleep(3)

threading.Thread(
    target=refresh,
    daemon=True
).start()

app.mainloop()