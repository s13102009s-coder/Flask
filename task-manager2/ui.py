import tkinter as tk

class AppButton(tk.Button):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, bg="#4CAF50", fg="white", **kwargs)

class AppEntry(tk.Entry):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, font=("Arial", 11), **kwargs)

class AppLabel(tk.Label):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, font=("Arial", 10), **kwargs)

class AppListbox(tk.Listbox):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, font=("Arial", 11), selectbackground="#2196F3", **kwargs)
