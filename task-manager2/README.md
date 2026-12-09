# Менеджер задач v0.2.0

Приложение для управления задачами, переработанное в модульную архитектуру (ООП) с графическим интерфейсом на `tkinter`.

## Архитектура проекта

Проект разделен на слои согласно заданию:

1. **`Task`** (`task.py`) — модель данных (`id`, `title`, `description`, `status`, `author`, `created_at`), методы `to_dict` и `from_dict`.
2. **`StorageManager`** (`storage.py`) — работа с JSON (`load`, `save`, `add`, `update`, `delete`).
3. **`Interface`** (`interface.py` + `ui.py`) — прослойка к `tkinter` с кастомными виджетами `AppButton`, `AppListbox`, `AppEntry`, `AppLabel`.
4. **`TaskManager`** (`task_manager.py`) — фасад, связывающий интерфейс и данные (`create_task`, `edit_task`, `delete_task`, `toggle_status`, `run`).

Точка входа — `main.py`.

## Как запустить

1. Убедитесь, что установлен Python 3.8+.
2. Запустите приложение:
   ```bash
   python main.py
