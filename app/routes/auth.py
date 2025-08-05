from flask import Blueprint, render_template, redirect, url_for, session, flash, request

auth_bp = Blueprint('auth', __name__, template_folder='templates')


USER_CREDENTIALS = {
    'username': 'admin',
    'password': '123'
}


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')

        if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
            session['user'] = username
            flash('Login Successful', 'success')
            return redirect(url_for('auth.login'))  
        else:
            flash('Invalid username or password', 'danger')

    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    flash('Logged Out', 'info')
    return redirect(url_for('auth.login'))
