import customtkinter as ctk
import threading
import time
import psutil
import pygetwindow as gw
from pathlib import Path


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BCIDashboard:

    def __init__(self):

        self.root = ctk.CTk()
        self.root.title("BCI Desktop Automation Dashboard")
        self.root.geometry("1200x700")

        self.build_ui()

        threading.Thread(
            target=self.update_dashboard,
            daemon=True
        ).start()

    def build_ui(self):

        title = ctk.CTkLabel(
            self.root,
            text="BCI Desktop Automation Framework",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=10)

        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.main_frame.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        self.main_frame.grid_rowconfigure(
            (0, 1),
            weight=1
        )

        # EEG COMMAND

        self.eeg_frame = ctk.CTkFrame(self.main_frame)
        self.eeg_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            self.eeg_frame,
            text="EEG Command",
            font=("Arial", 18, "bold")
        ).pack(pady=5)

        self.eeg_label = ctk.CTkLabel(
            self.eeg_frame,
            text="Waiting..."
        )
        self.eeg_label.pack()

        # CURRENT AUTOMATION

        self.auto_frame = ctk.CTkFrame(self.main_frame)
        self.auto_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            self.auto_frame,
            text="Current Automation",
            font=("Arial", 18, "bold")
        ).pack(pady=5)

        self.auto_label = ctk.CTkLabel(
            self.auto_frame,
            text="Idle"
        )
        self.auto_label.pack()

        # ACTIVE WINDOW

        self.window_frame = ctk.CTkFrame(self.main_frame)
        self.window_frame.grid(
            row=0,
            column=2,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            self.window_frame,
            text="Active Window",
            font=("Arial", 18, "bold")
        ).pack(pady=5)

        self.window_label = ctk.CTkLabel(
            self.window_frame,
            text="None"
        )
        self.window_label.pack()

        # RUNNING APPS

        self.apps_frame = ctk.CTkFrame(self.main_frame)
        self.apps_frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            self.apps_frame,
            text="Running Applications",
            font=("Arial", 18, "bold")
        ).pack()

        self.apps_box = ctk.CTkTextbox(
            self.apps_frame,
            width=350,
            height=250
        )
        self.apps_box.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        # COMMAND HISTORY

        self.log_frame = ctk.CTkFrame(self.main_frame)
        self.log_frame.grid(
            row=1,
            column=1,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            self.log_frame,
            text="Command History",
            font=("Arial", 18, "bold")
        ).pack()

        self.log_box = ctk.CTkTextbox(
            self.log_frame,
            width=350,
            height=250
        )
        self.log_box.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        # SYSTEM STATUS

        self.status_frame = ctk.CTkFrame(self.main_frame)
        self.status_frame.grid(
            row=1,
            column=2,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            self.status_frame,
            text="System Status",
            font=("Arial", 18, "bold")
        ).pack(pady=5)

        self.cpu_label = ctk.CTkLabel(
            self.status_frame,
            text=""
        )
        self.cpu_label.pack()

        self.mem_label = ctk.CTkLabel(
            self.status_frame,
            text=""
        )
        self.mem_label.pack()

    def get_active_window(self):

        try:
            win = gw.getActiveWindow()

            if win:
                return win.title

        except:
            pass

        return "Unknown"

    def get_running_apps(self):

        apps = []

        for proc in psutil.process_iter(["name"]):

            try:
                apps.append(proc.info["name"])

            except:
                pass

        return apps[:25]

    def read_logs(self):

        log_file = Path("command_history.log")

        if not log_file.exists():
            return "No logs"

        try:
            with open(
                "command_history.log",
                "r"
            ) as f:

                return f.read()

        except:
            return "Error reading logs"

    def update_dashboard(self):

        while True:

            try:

                active_window = self.get_active_window()

                self.window_label.configure(
                    text=active_window
                )

                apps = self.get_running_apps()

                self.apps_box.delete(
                    "1.0",
                    "end"
                )

                self.apps_box.insert(
                    "end",
                    "\n".join(apps)
                )

                logs = self.read_logs()

                self.log_box.delete(
                    "1.0",
                    "end"
                )

                self.log_box.insert(
                    "end",
                    logs
                )

                self.cpu_label.configure(
                    text=f"CPU Usage: {psutil.cpu_percent()}%"
                )

                self.mem_label.configure(
                    text=f"Memory Usage: {psutil.virtual_memory().percent}%"
                )

            except Exception as e:
                print(e)

            time.sleep(2)

    def run(self):

        self.root.mainloop()


if __name__ == "__main__":

    dashboard = BCIDashboard()
    dashboard.run()