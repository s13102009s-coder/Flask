import tkinter as tk
from tkinter import messagebox
from ui import AppButton, AppEntry, AppLabel, AppListbox

class Interface:
    def __init__(self, root):
        self.root = root
        self.root.title("Менеджер задач v0.2.0")
        self.root.geometry("600x500")
        self.build()

    def build(self):
        AppLabel(self.root, text="Название задачи:").pack(pady=(10, 0), anchor="w", padx=10)
        self.entry_title = AppEntry(self.root)
        self.entry_title.pack(padx=10, fill=tk.X)

        AppLabel(self.root, text="Описание:").pack(pady=(10, 0), anchor="w", padx=10)
        self.entry_desc = AppEntry(self.root)
        self.entry_desc.pack(padx=10, fill=tk.X)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10, fill=tk.X, padx=10)

        self.btn_add = AppButton(btn_frame, text="Добавить", bg="#4CAF50")
        self.btn_add.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        self.btn_edit = AppButton(btn_frame, text="Редактировать", bg="#2196F3")
        self.btn_edit.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        self.btn_delete = AppButton(btn_frame, text="Удалить", bg="#f44336")
        self.btn_delete.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        self.btn_toggle = AppButton(btn_frame, text="Сменить статус", bg="#FF9800")
        self.btn_toggle.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        self.listbox = AppListbox(self.root)
        self.listbox.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    def get_input(self):
        return self.entry_title.get().strip(), self.entry_desc.get().strip()

    def show_tasks(self, tasks):
        self.listbox.delete(0, tk.END)
        for task in tasks:
            status_icon = "✓" if task.status == "done" else "○"
            self.listbox.insert(tk.END, f"[{status_icon}] {task.title} ({task.created_at})")

    def ask_confirm(self, message):
        return messagebox.askyesno("Подтверждение", message)

    def show_error(self, message):
        messagebox.showerror("Ошибка", message)

    def clear_inputs(self):
        self.entry_title.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)

    def get_selected_index(self):
        selection = self.listbox.curselection()
        return selection[0] if selection else None
