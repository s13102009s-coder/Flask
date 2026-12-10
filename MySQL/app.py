from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)
class Database:
    def __init__(self, host='localhost', user='root', password='', db='flask_auth'):
        self.host = host
        self.user = user
        self.password = password
        self.db = db

    def _connect(self):
        """Внутренний метод для подключения (инкапсуляция)"""
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.db,
            cursorclass=pymysql.cursors.DictCursor
        )

    def get_user(self, username):
        """П.3: Метод получения данных (возвращает запись или None)"""
        connection = None
        try:
            connection = self._connect()
            with connection.cursor() as cursor:
                sql = "SELECT * FROM users WHERE user_name = %s"
                cursor.execute(sql, (username,))
                result = cursor.fetchone()
                return result
        except pymysql.MySQLError as e:
            print(f"Ошибка БД: {e}")
            return None
        finally:
            if connection:
                connection.close()

db = Database()

@app.route('/login', methods=['GET', 'POST'])
def login():
    error_message = ""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        try:
            if not username or not password:
                raise ValueError("Заполните все поля")
            
            user = db.get_user(username)
            
            if user and user['user_password'] == password:
                return redirect(url_for('login', success='1'))
            else:
                raise ValueError("Неверное имя пользователя или пароль")
                
        except Exception as e:
            error_message = str(e)

    return render_template('login.html', error_message=error_message, success=request.args.get('success'))

if __name__ == '__main__':
    app.run(debug=True)
