from storage import StorageManager
from interface import Interface
from task import Task

class TaskManager:
    def __init__(self, root):
        self.storage = StorageManager()
        self.ui = Interface(root)
        self.tasks = self.storage.load()

        # Привязка кнопок к методам
        self.ui.btn_add.config(command=self.create_task)
        self.ui.btn_edit.config(command=self.edit_task)
        self.ui.btn_delete.config(command=self.delete_task)
        self.ui.btn_toggle.config(command=self.toggle_status)

        self.refresh_ui()

    def refresh_ui(self):
        self.ui.show_tasks(self.tasks)

    def create_task(self):
        title, desc = self.ui.get_input()
        if not title:
            self.ui.show_error("Название задачи не может быть пустым!")
            return
        
        new_task = Task(title=title, description=desc)
        self.storage.add(new_task, self.tasks)
        self.ui.clear_inputs()
        self.refresh_ui()

    def edit_task(self):
        idx = self.ui.get_selected_index()
        if idx is None:
            self.ui.show_error("Выберите задачу для редактирования!")
            return

        title, desc = self.ui.get_input()
        if not title:
            self.ui.show_error("Название не может быть пустым!")
            return

        task_id = self.tasks[idx].id
        updated_data = {"title": title, "description": desc}
        
        self.storage.update(task_id, updated_data, self.tasks)
        self.ui.clear_inputs()
        self.refresh_ui()

    def delete_task(self):
        idx = self.ui.get_selected_index()
        if idx is None:
            self.ui.show_error("Выберите задачу для удаления!")
            return

        task_id = self.tasks[idx].id
        if self.ui.ask_confirm("Вы уверены, что хотите удалить эту задачу?"):
            self.storage.delete(task_id, self.tasks)
            self.refresh_ui()

    def toggle_status(self):
        idx = self.ui.get_selected_index()
        if idx is None:
            self.ui.show_error("Выберите задачу для смены статуса!")
            return

        task = self.tasks[idx]
        new_status = "done" if task.status == "new" else "new"
        self.storage.update(task.id, {"status": new_status}, self.tasks)
        self.refresh_ui()

    def run(self):
        self.ui.root.mainloop()
