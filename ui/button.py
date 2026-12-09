import tkinter as tk

class AppButton(tk.Button):
    def __init__(self, master=None, text="", command=None, background="#4a7cbf", **kwargs):
        super().__init__(
            master,
            text=text,
            command=command,
            background=background,
            foreground="white",
            relief="flat",
            padx=10,
            pady=5,
            **kwargs
        )
