from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

USERS = {
    "admin": "12345",
    "user": "password"
}

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    error_message = ""
    
    if request.method == 'POST':
        try:
            
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '').strip()
            
            
            if not username or not password:
                raise ValueError("Заполните все поля")
                
            if username in USERS and USERS[username] == password:
        
                return redirect(url_for('login_page')) 
            else:
                raise ValueError("Неверное имя пользователя или пароль")
                
        except Exception as e:

            error_message = str(e)

 
    return render_template('index.html', error_message=error_message)


if __name__ == '__main__':
    app.run(debug=True)
