# Flask-блог: новые фичи

Доработка Flaskr из официального руководства. Добавлены лайки, теги, удаление, поиск/сортировка, профиль.

## Реализовано
1. **Лайки** — таблица `likes`, роут `POST /like/<id>`, `INSERT OR IGNORE`.
2. **Теги** — поле `tags` в `post`, вывод чипсами через `split(",")`.
3. **Удаление своих постов** — `POST /delete/<id>`, проверка `author_id == g.user['id']`, иначе `abort(403)`.
4. **Поиск и сортировка** — `request.args.get('q')` и `sort`, `WHERE title LIKE ?`, `ORDER BY created`.
5. **Профиль** — `/user/<username>`, шаблон `profile.html`.
