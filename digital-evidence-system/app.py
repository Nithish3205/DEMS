from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import hashlib
import os

app = Flask(__name__)
app.secret_key = "dems_secret_key"
app.config["TEMPLATES_AUTO_RELOAD"] = True
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ─── DB CONNECTION ───────────────────────────────────────
def get_db():
    conn = sqlite3.connect("dems.db")
    conn.row_factory = sqlite3.Row  # lets you use ev.name instead of ev[0]
    return conn

# ─── HOME ────────────────────────────────────────────────
@app.route("/")
def home():
    return render_template("landing.html")

# ─── LOGIN ───────────────────────────────────────────────
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        hashed = hashlib.sha256(password.encode()).hexdigest()

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, hashed)
        ).fetchone()
        db.close()

        if user:
            session["user"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        else:
            error = "Invalid Credentials!"

    return render_template("login.html", error=error)

# ─── LOGOUT ──────────────────────────────────────────────
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

# ─── DASHBOARD ───────────────────────────────────────────
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    db = get_db()
    total = db.execute("SELECT COUNT(*) FROM evidence").fetchone()[0]
    total_cases = db.execute("SELECT COUNT(DISTINCT case_id) FROM evidence").fetchone()[0]
    verified = db.execute("SELECT COUNT(*) FROM evidence WHERE status='verified'").fetchone()[0]
    tampered = db.execute("SELECT COUNT(*) FROM evidence WHERE status='tampered'").fetchone()[0]
    pending = db.execute("SELECT COUNT(*) FROM evidence WHERE status='pending'").fetchone()[0]
    tampered_list = db.execute(
        "SELECT * FROM evidence WHERE status='tampered' ORDER BY timestamp DESC"
    ).fetchall()
    db.close()

    return render_template("dashboard.html",
        active="dashboard",
        total=total,
        total_cases=total_cases,
        verified=verified,
        tampered=tampered,
        pending=pending,
        tampered_list=tampered_list
    )

# ─── ADD EVIDENCE ─────────────────────────────────────────
@app.route("/add", methods=["GET", "POST"])
def add_evidence():
    if "user" not in session:
        return redirect(url_for("login"))

    hash_value = None

    if request.method == "POST":
        case_id = request.form.get("caseid").upper()
        name = request.form.get("name")
        description = request.form.get("description")
        file = request.files.get("file")

        if file:
            # hash the file
            file_bytes = file.read()
            hash_value = hashlib.sha256(file_bytes).hexdigest()

            # save the file
            filename = file.filename
            file.seek(0)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

            # save to db
            db = get_db()
            db.execute(
                "INSERT INTO evidence (case_id, name, description, filename, hash, status) VALUES (?,?,?,?,?,?)",
                (case_id, name, description, filename, hash_value, "pending")
            )
            db.commit()
            db.close()

    return render_template("add.html",
        active="add",
        hash=hash_value
    )

# ─── VIEW EVIDENCE ────────────────────────────────────────
@app.route("/view")
def view_evidence():
    if "user" not in session:
        return redirect(url_for("login"))

    db = get_db()
    evidence = db.execute(
        "SELECT * FROM evidence ORDER BY timestamp DESC"
    ).fetchall()
    db.close()

    return render_template("view.html",
        active="view",
        evidence=evidence
    )

# ─── DELETE EVIDENCE (admin only) ────────────────────────
@app.route("/delete/<int:evidence_id>")
def delete_evidence(evidence_id):
    if "user" not in session:
        return redirect(url_for("login"))
    if session["role"] != "admin":
        return redirect(url_for("dashboard"))

    db = get_db()
    db.execute("DELETE FROM evidence WHERE id=?", (evidence_id,))
    db.commit()
    db.close()

    return redirect(url_for("view_evidence"))

# ─── VERIFY EVIDENCE ──────────────────────────────────────
@app.route("/verify", methods=["GET", "POST"])
def verify():
    if "user" not in session:
        return redirect(url_for("login"))

    db = get_db()
    evidence = db.execute("SELECT * FROM evidence ORDER BY timestamp DESC").fetchall()

    result = None
    original_hash = None
    new_hash = None

    if request.method == "POST":
        evidence_id = request.form.get("evidence_id")
        original_hash = request.form.get("original_hash")
        file = request.files.get("file")

        if file:
            file_bytes = file.read()
            new_hash = hashlib.sha256(file_bytes).hexdigest()

            if original_hash == new_hash:
                result = "verified"
            else:
                result = "tampered"
                # update status in db
                db.execute(
                    "UPDATE evidence SET status='tampered' WHERE id=?",
                    (evidence_id,)
                )
                db.commit()

    db.close()

    return render_template("verify.html",
        active="verify",
        evidence=evidence,
        result=result,
        original_hash=original_hash,
        new_hash=new_hash
    )

# ─── REPORTS ──────────────────────────────────────────────
@app.route("/reports")
def reports():
    if "user" not in session:
        return redirect(url_for("login"))

    db = get_db()
    total = db.execute("SELECT COUNT(*) FROM evidence").fetchone()[0]
    total_cases = db.execute("SELECT COUNT(DISTINCT case_id) FROM evidence").fetchone()[0]
    verified = db.execute("SELECT COUNT(*) FROM evidence WHERE status='verified'").fetchone()[0]
    tampered = db.execute("SELECT COUNT(*) FROM evidence WHERE status='tampered'").fetchone()[0]
    pending = db.execute("SELECT COUNT(*) FROM evidence WHERE status='pending'").fetchone()[0]

    # percentage for progress bar
    verified_percent = round((verified / total * 100), 1) if total > 0 else 0
    tampered_percent = round((tampered / total * 100), 1) if total > 0 else 0
    pending_percent = round((pending / total * 100), 1) if total > 0 else 0

    # cases breakdown
    cases = db.execute("""
        SELECT case_id, COUNT(*) as count,
        MAX(status) as status
        FROM evidence
        GROUP BY case_id
        ORDER BY case_id
    """).fetchall()

    db.close()

    return render_template("reports.html",
        active="reports",
        total=total,
        total_cases=total_cases,
        verified=verified,
        tampered=tampered,
        pending=pending,
        verified_percent=verified_percent,
        tampered_percent=tampered_percent,
        pending_percent=pending_percent,
        cases=cases
    )

# ─── RUN ──────────────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)