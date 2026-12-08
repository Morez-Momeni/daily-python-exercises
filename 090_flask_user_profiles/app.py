from flask import Flask
from markupsafe import escape
from flask import render_template
from users import USERS

#Build_App
app = Flask("T")


#Routes
@app.route('/user/<username>')
def show_user_profile(username):
    for user in USERS:
        if user['name'] == username:
            return render_template('index.html', user=user)

    return f"user {username} not found"


@app.route("/users")
def users():
    return render_template('users.html', users=USERS)


@app.route("/login/<username>,<password>")
def login(username, password):
    for user in USERS:
        if user['name'] == username and user['password'] == password:

            if user['status']:
                return "Already logged in"

            user['status'] = True

            return render_template('login.html', person=username)

    return f"user {username} not found"


@app.route("/logout/<username>")
def logout(username):
    for user in USERS:
        if user['name'] == username and user['status']:

            user['status'] = False

            return render_template('logout.html', person=username)

    return f"User {username} not found"

if __name__ == '__main__':
    app.run()
