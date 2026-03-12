# from flask import Flask, render_template ,request ,Response , redirect ,url_for,session

# app = Flask(__name__)
# app.secret_key ="dems_secret_key"

# @app.route("/")
# def home():
#     return render_template("landing.html")

# @app.route("/login" , methods=["GET","POST"])
# def login():
#     error = None
#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")

#         if username == "admin" and password == "admin123":
#             session["user"] = username
#             session["role"] = "admin"

#             return redirect(url_for("dashboard"))
        
#         elif username == "user" and password == "user123":
#             session["user"] = username
#             session["role"] = "user"

#             return redirect(url_for("dashboard"))
        
#         else:
#             error = "Invalid credentials!"
#             return render_template("login.html",error=error)
        

#     return render_template("login.html")    

# @app.route("/dashboard")
# def dashboard():
#     if "user" not in session:
#         return redirect(url_for("login"))
#     return render_template("dashboard.html", active = "dashboard",
#                            total=5,
#         total_cases=3,
#         verified=3,
#         tampered=1,
#         pending=1,
#         tampered_list=[
#             {"name": "CCTV Footage", "case_id": "CASE 101"},
#             {"name": "Email Screenshot", "case_id": "CASE 103"},
#             ]
#         )
        

# @app.route("/logout")
# def logout():
#     session.clear()
#     return redirect(url_for("login"))

# @app.route("/add")
# def add():
#     if "user" not in session:
#         return redirect(url_for("login"))

#     return render_template("add.html" , active = "add")

# @app.route("/view")
# def view_evidence():
#     if "user" not in session:
#         return redirect(url_for("login"))
#     return render_template("view.html" , active = "view")
                           

# @app.route("/verify")
# def verify_evidence():
#     if "user" not in session:
#         return redirect(url_for("login"))
#     return render_template("verify.html" , active = "verify")


# @app.route("/reports")
# def reports():
#     return render_template("reports.html" , active = "reports",
#         total=5,
#         total_cases=3,
#         verified=3,
#         tampered=1,
#         pending=1,
#         verified_percent=60,
#         tampered_percent=20,
#         pending_percent=20,
#         cases=[
#             {"case_id": "CASE 101", "count": 2, "status": "verified"},
#             {"case_id": "CASE 102", "count": 1, "status": "tampered"},
#             {"case_id": "CASE 103", "count": 1, "status": "pending"},
#         ]
# )


# if __name__ == "__main__":
#     app.run(debug=True)
    