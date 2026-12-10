from flask import Flask, request, render_template, session, redirect, url_for
from database import Database

app = Flask(__name__)
app.secret_key = "change-me" 
db = Database()

@app.route("/register", methods=["GET", "POST"])
def register():
    error_message = ""
    
    if request.method == "POST":
        name = request.form.get("username", "").strip()
        pwd = request.form.get("password", "").strip()
        
        try:
            if not name or not pwd:
                raise ValueError("Заполните все поля")
            
            user_id = db.create_user(name, pwd)
            
            if user_id:
                session['username'] = name
                return redirect(url_for('profile'))
            else:
                raise ValueError("Ошибка базы данных при создании")
                
        except Exception as e:
            error_message = str(e)
    return render_template("register.html", error_message=error_message)


@app.route("/profile")
def profile():
    """Страница успешной регистрации"""
    if 'username' not in session:
        return redirect(url_for('register'))
    return render_template("profile.html", username=session['username'])

if __name__ == '__main__':
    app.run(debug=True)
