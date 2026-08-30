from flask import Flask, render_template, request, redirect, url_for, session

from main import (
    users,
    FACILITY_INDEX,
    login_logic,
    register_user,
    delete_user,
    search_users,
    check_access,
    get_matrix,
    get_concepts
)

app = Flask(__name__)

# Used by Flask sessions
app.secret_key = "cc212-midterm-project"


def current_user():
    username = session.get("username")

    if username:
        return users.get(username)

    return None


# ============================================================
# LOGIN PAGE
# ============================================================

@app.route("/")
def index():

    if "username" in session:
        return redirect(url_for("dashboard"))

    return render_template(
        "index.html",
        page="login",
        user=None
    )


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if login_logic(username, password):

        session["username"] = username

        return redirect(url_for("dashboard"))

    return render_template(
        "index.html",
        page="login",
        user=None,
        message="Invalid username or password.",
        error=True
    )


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("index"))


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        page="dashboard",
        user=user,
        facilities=FACILITY_INDEX.keys(),
        concepts=get_concepts()
    )


# ============================================================
# PROFILE
# ============================================================

@app.route("/profile")
def profile():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        page="profile",
        user=user,
        username=session["username"]
    )


# ============================================================
# FACILITY ACCESS
# ============================================================

@app.route("/access", methods=["GET", "POST"])
def access():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    facility = ""

    if request.method == "POST":
        facility = request.form.get("facility", "")

    granted = None

    if facility:
        granted = check_access(
            session["username"],
            facility
        )

    return render_template(
        "index.html",
        page="access",
        user=user,
        facilities=FACILITY_INDEX.keys(),
        selected=facility,
        granted=granted
    )


# ============================================================
# ACCESS MATRIX
# ============================================================

@app.route("/matrix")
def matrix():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        page="matrix",
        user=user,
        facilities=FACILITY_INDEX.keys(),
        matrix=get_matrix()
    )


# ============================================================
# DISCRETE STRUCTURES CONCEPTS
# ============================================================

@app.route("/concepts")
def concepts():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        page="concepts",
        user=user,
        concepts=get_concepts()
    )


# ============================================================
# USER MANAGEMENT
# ============================================================

@app.route("/users")
def users_page():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    if user["role"] not in {"Admin", "Staff"}:
        return redirect(url_for("dashboard"))

    return render_template(
        "index.html",
        page="users",
        user=user,
        all_users=users
    )


# ============================================================
# SEARCH USERS
# ============================================================

@app.route("/search", methods=["POST"])
def search():

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    keyword = request.form.get(
        "keyword",
        ""
    )

    results = search_users(keyword)

    return render_template(
        "index.html",
        page="users",
        user=user,
        all_users=results
    )


# ============================================================
# REGISTER
# ============================================================

@app.route("/register", methods=["POST"])
def register():

    username = request.form.get(
        "username",
        ""
    ).strip()

    name = request.form.get(
        "name",
        ""
    ).strip()

    password = request.form.get(
        "password",
        ""
    )

    user_id = request.form.get(
        "user_id",
        ""
    ).strip()

    role = request.form.get(
        "role",
        ""
    )

    success, message = register_user(
        username,
        name,
        password,
        user_id,
        role
    )

    return render_template(
        "index.html",
        page="login",
        user=None,
        message=message,
        error=not success
    )


# ============================================================
# DELETE USER - ADMIN
# ============================================================

@app.route(
    "/admin/delete/<username>",
    methods=["POST"]
)
def delete(username):

    user = current_user()

    if not user:
        return redirect(url_for("index"))

    if user["role"] != "Admin":
        return redirect(url_for("dashboard"))

    success, message = delete_user(username)

    return render_template(
        "index.html",
        page="users",
        user=user,
        all_users=users,
        message=message,
        error=not success
    )


# ============================================================
# START FLASK
# ============================================================

if __name__ == "__main__":

    app.run(debug=True)
