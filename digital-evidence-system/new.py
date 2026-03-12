from flask import Flask , render_template , request , redirect , url_for , session , Response

app = Flask(__name__)
app.secret_key ="supersecret"

@app.route("/",methods= ["GET","POST"])
def login():
    if request.method == "POST": 
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "admin123":
            session["user"] = username
            return redirect(url_for("welcome"))
        
        else:
            return Response("Invalid Credentials.Try again!",mimetype="text/plain")
        

    return'''
            <h2>Login Page</h2>
            <form method="POST">
            username:  <input type="text" name="username"><br>
            Password:  <input type="password" name="password"><br>
            <input type="Submit" value="Login"><br>

            </form>

'''

@app.route("/welcome")
def welcome():
    if "user" in session:
        return f'''
        <h2>Welcome, {session["user"]}!</h2>
        <a href={url_for('logout')}>Logout</a>

    ''' 

    return redirect(url_for("login"))


#logout


@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect(url_for("login"))



if __name__ == "__main__":
    app.run(debug=True)