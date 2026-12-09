import tkinter as tk
from ui.button import AppButton


class Interface:
    def __init__(self, manager):
        self.manager = manager
        self.root = tk.Tk()
        self.root.geometry("400x400")
        self.root.iconbitmap("../assets/icon.ico") 

        self.frame_memu = None
        self.frame_tasks = None
        self.tasks = None

        self.init()

    def init(self):
        """Инициализация фреймов (твой init)"""
        self.frame_memu = tk.Frame(self.root, background="#000000", width=400, height=400)
        AppButton(self.frame_memu, text="Посмотреть задачи", command=self.show_all_tasks).pack(pady=5)
        AppButton(self.frame_memu, text="Выход", command=self.root.quit, background="red").pack(pady=5)
        self.frame_memu.pack_propagate(False)

        self.frame_tasks = tk.Frame(self.root, background="#000000", width=400, height=400)
        AppButton(self.frame_tasks, text="В меню", command=self.create_menu).pack(pady=5)
        self.tasks = tk.Listbox(self.frame_tasks, width=400, height=400)
        self.tasks.pack()
        self.frame_tasks.pack_propagate(False)

    def show_all_tasks(self):
        """Показ всех задач (твой show_all_tasks)"""
        self.frame_memu.pack_forget()
        self.frame_tasks.pack()
        self.tasks.delete(0, tk.END)
        for task in self.manager.collection:
            self.tasks.insert(tk.END, task)

    def create_menu(self):
        """Возврат в меню (твой create_menu)"""
        self.frame_memu.pack()
        self.frame_tasks.pack_forget()
