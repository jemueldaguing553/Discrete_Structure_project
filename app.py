from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash

app = Flask(__name__)
app.secret_key = "student_access_system_secret_key"


# ============================================================
# LOGIN-BASED STUDENT ACCESS AND DATA MANAGEMENT SYSTEM
# ============================================================


# ============================================================
# 1. DATA
# ============================================================

users = {
    "admin": {
        "name": "System Administrator",
        "password": "admin123",
        "id": "ADMIN001",
        "role": "Admin"
    },

    "student1": {
        "name": "Juan Dela Cruz",
        "password": "student123",
        "id": "2026001",
        "role": "Student"
    },

    "staff1": {
        "name": "Maria Santos",
        "password": "staff123",
        "id": "STAFF001",
        "role": "Staff"
    }
}


# ============================================================
# 2. SETS
# ============================================================

ROLES = {"Admin", "Staff", "Student"}

FACILITIES = {
    "Computer Laboratory",
    "Library",
    "Faculty Room",
    "Server Room",
    "Student Lounge"
}


AUTHORIZED_ROLES = {
    "Computer Laboratory": {"Admin", "Staff", "Student"},
    "Library": {"Admin", "Staff", "Student"},
    "Faculty Room": {"Admin", "Staff"},
    "Server Room": {"Admin"},
    "Student Lounge": {"Admin", "Staff", "Student"}
}


# ============================================================
# 3. RELATION
# ============================================================

ACCESS_RELATION = set()

for facility, allowed_roles in AUTHORIZED_ROLES.items():
    for role in allowed_roles:
        ACCESS_RELATION.add((role, facility))


# ============================================================
# 4. FUNCTIONS
# ============================================================

def get_user_role(username):
    return users[username]["role"]


FACILITY_INDEX = {
    "Computer Laboratory": 0,
    "Library": 1,
    "Faculty Room": 2,
    "Server Room": 3,
    "Student Lounge": 4
}


# ============================================================
# 5. NUMBER THEORY
# ============================================================

def modular_checksum(text):
    total = 0

    for character in text:
        total += ord(character)

    return total % 97


# ============================================================
# 6. PROPOSITIONAL LOGIC
# ============================================================

def login_logic(username, password):

    P = username in users

    if not P:
        return False

    Q = users[username]["password"] == password

    R = users[username]["role"] in ROLES

    return P and Q and R


# ============================================================
# 7. PREDICATE LOGIC / QUANTIFIERS
# ============================================================

def exists_authorized_role(facility):

    allowed_roles = AUTHORIZED_ROLES[facility]

    return any(
        role in allowed_roles
        for role in ROLES
    )


def all_roles_are_valid(facility):

    allowed_roles = AUTHORIZED_ROLES[facility]

    return all(
        role in ROLES
        for role in allowed_roles
    )


# ============================================================
# 8. ACCESS CONTROL MATRIX
# ============================================================

ROLE_LIST = ["Admin", "Staff", "Student"]

ACCESS_MATRIX = []

for role in ROLE_LIST:

    row = []

    for facility in FACILITY_INDEX:

        if (role, facility) in ACCESS_RELATION:
            row.append(1)
        else:
            row.append(0)

    ACCESS_MATRIX.append(row)


# ============================================================
# 9. MATRIX ACCESS CHECK
# ============================================================

def matrix_access_check(role, facility):

    role_index = ROLE_LIST.index(role)
    facility_index = FACILITY_INDEX[facility]

    return ACCESS_MATRIX[role_index][facility_index] == 1


# ============================================================
# 10. DIRECT PROOF
# ============================================================

def prove_access_rule(username, facility):

    role = get_user_role(username)

    user_exists = username in users
    role_valid = role in ROLES
    relation_exists = (role, facility) in ACCESS_RELATION

    if user_exists and role_valid and relation_exists:
        return True

    return False


# ============================================================
# LOGIN REQUIRED
# ============================================================

def logged_in_user():
    username = session.get("username")

    if username and username in users:
        return username

    return None


# ============================================================
# MAIN PAGE
# ============================================================

@app.route("/")
def index():

    username = logged_in_user()

    if username:

        user = users[username]

        return render_template(
            "index.html",
            logged_in=True,
            username=username,
            user=user,
            users=users,
            facilities=list(FACILITY_INDEX.keys()),
            roles=ROLE_LIST,
            matrix=ACCESS_MATRIX,
            authorized_roles=AUTHORIZED_ROLES
        )

    return render_template(
        "index.html",
        logged_in=False
    )


# ============================================================
# REGISTER
# ============================================================

@app.route("/register", methods=["POST"])
def register():

    username = request.form.get("username", "").strip()
    name = request.form.get("name", "").strip()
    password = request.form.get("password", "").strip()
    user_id = request.form.get("id", "").strip()
    role = request.form.get("role", "").strip()

    if username in users:
        flash("Username already exists.", "error")
        return redirect(url_for("index"))

    if role not in {"Student", "Staff"}:
        flash("Invalid role selected.", "error")
        return redirect(url_for("index"))

    users[username] = {
        "name": name,
        "password": password,
        "id": user_id,
        "role": role
    }

    checksum = modular_checksum(password)

    flash(
        f"Registration successful! Password checksum: {checksum}",
        "success"
    )

    return redirect(url_for("index"))


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    if login_logic(username, password):

        session["username"] = username

        flash("Login successful!", "success")

        return redirect(url_for("index"))

    flash("Invalid username or password.", "error")

    return redirect(url_for("index"))


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("index"))


# ============================================================
# ADD USER - ADMIN ONLY
# ============================================================

@app.route("/add-user", methods=["POST"])
def add_user():

    current_user = logged_in_user()

    if not current_user or users[current_user]["role"] != "Admin":
        flash("Unauthorized access.", "error")
        return redirect(url_for("index"))

    username = request.form.get("username", "").strip()
    name = request.form.get("name", "").strip()
    password = request.form.get("password", "").strip()
    user_id = request.form.get("id", "").strip()
    role = request.form.get("role", "").strip()

    if username in users:
        flash("Username already exists.", "error")
        return redirect(url_for("index"))

    if role not in {"Student", "Staff"}:
        flash("Invalid role.", "error")
        return redirect(url_for("index"))

    users[username] = {
        "name": name,
        "password": password,
        "id": user_id,
        "role": role
    }

    flash("User added successfully.", "success")

    return redirect(url_for("index"))


# ============================================================
# DELETE USER - ADMIN ONLY
# ============================================================

@app.route("/delete-user/<username>")
def delete_user(username):

    current_user = logged_in_user()

    if not current_user or users[current_user]["role"] != "Admin":
        flash("Unauthorized access.", "error")
        return redirect(url_for("index"))

    if username == "admin":
        flash("Administrator cannot be deleted.", "error")
        return redirect(url_for("index"))

    if username not in users:
        flash("User not found.", "error")
        return redirect(url_for("index"))

    del users[username]

    flash("User deleted successfully.", "success")

    return redirect(url_for("index"))


# ============================================================
# CHECK FACILITY ACCESS
# ============================================================

@app.route("/check-access", methods=["POST"])
def check_access():

    username = logged_in_user()

    if not username:
        return jsonify({
            "success": False,
            "message": "Please login first."
        })

    facility = request.form.get("facility")

    if facility not in FACILITY_INDEX:
        return jsonify({
            "success": False,
            "message": "Invalid facility."
        })

    role = get_user_role(username)

    exists = exists_authorized_role(facility)
    valid = all_roles_are_valid(facility)

    relation = (role, facility) in ACCESS_RELATION

    matrix_result = matrix_access_check(role, facility)

    proof = prove_access_rule(username, facility)

    access_granted = (
        exists
        and valid
        and relation
        and matrix_result
        and proof
    )

    return jsonify({
        "success": access_granted,
        "message": (
            "ACCESS GRANTED"
            if access_granted
            else "ACCESS DENIED"
        ),
        "user": users[username]["name"],
        "role": role,
        "facility": facility,
        "exists": exists,
        "valid": valid,
        "relation": relation,
        "matrix": matrix_result,
        "proof": proof
    })


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":
    app.run(debug=True)
