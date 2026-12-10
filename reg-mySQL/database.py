import pymysql

class Database:
    def __init__(self, host='localhost', user='root', password='', db='flask_auth'):
        self.host = host
        self.user = user
        self.password = password
        self.db = db
        self.conn = None

    def connect(self):
        """Подключение к БД"""
        self.conn = pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.db,
            cursorclass=pymysql.cursors.DictCursor
        )
        return self.conn

    def create_user(self, name, password):
        """Метод БД create_user (Пункт 3 из задания)"""
        try:
            if not self.conn:
                self.connect()
            
            with self.conn.cursor() as cur:
                # Вставляем нового пользователя
                sql = "INSERT INTO users (user_name, user_password) VALUES (%s, %s)"
                cur.execute(sql, (name, password))
                
            self.conn.commit()
            return cur.lastrowid
        except pymysql.MySQLError as e:
            print(f"Ошибка при создании пользователя: {e}")
            return None
        finally:
            if self.conn:
                self.conn.close()
                self.conn = None
