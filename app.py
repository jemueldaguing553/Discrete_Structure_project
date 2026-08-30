from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# ============================================================
# SETS
# ============================================================

USER_TYPES = {
    "Student",
    "Faculty",
    "Staff",
    "Visitor",
    "Authorized User",
    "Restricted User"
}

FACILITIES = {
    "Library",
    "Computer Laboratory",
    "Faculty Room",
    "Registrar Office",
    "Research Room"
}


# ============================================================
# RELATION
# ============================================================

ACCESS_RELATION = {
    ("Student", "Library"),
    ("Student", "Computer Laboratory"),

    ("Faculty", "Library"),
    ("Faculty", "Computer Laboratory"),
    ("Faculty", "Faculty Room"),
    ("Faculty", "Registrar Office"),
    ("Faculty", "Research Room"),

    ("Staff", "Library"),
    ("Staff", "Registrar Office"),

    ("Visitor", "Library"),

    ("Authorized User", "Library"),
    ("Authorized User", "Computer Laboratory"),
    ("Authorized User", "Research Room")
}


# ============================================================
# ACCESS MATRIX
# ============================================================

ACCESS_MATRIX = {
    "Student": {
        "Library": 1,
        "Computer Laboratory": 1,
        "Faculty Room": 0,
        "Registrar Office": 0,
        "Research Room": 0
    },

    "Faculty": {
        "Library": 1,
        "Computer Laboratory": 1,
        "Faculty Room": 1,
        "Registrar Office": 1,
        "Research Room": 1
    },

    "Staff": {
        "Library": 1,
        "Computer Laboratory": 0,
        "Faculty Room": 0,
        "Registrar Office": 1,
        "Research Room": 0
    },

    "Visitor": {
        "Library": 1,
        "Computer Laboratory": 0,
        "Faculty Room": 0,
        "Registrar Office": 0,
        "Research Room": 0
    },

    "Authorized User": {
        "Library": 1,
        "Computer Laboratory": 1,
        "Faculty Room": 0,
        "Registrar Office": 0,
        "Research Room": 1
    },

    "Restricted User": {
        "Library": 0,
        "Computer Laboratory": 0,
        "Faculty Room": 0,
        "Registrar Office": 0,
        "Research Room": 0
    }
}


# ============================================================
# FACILITY CODES
# NUMBER THEORY / MODULAR ARITHMETIC
# ============================================================

FACILITY_CODES = {
    "Library": 101,
    "Computer Laboratory": 102,
    "Faculty Room": 103,
    "Registrar Office": 104,
    "Research Room": 105
}


# ============================================================
# DATA RECORDS
# ============================================================

ACCESS_RECORDS = []


# ============================================================
# PREDICATE LOGIC
# A(x, y): x is allowed to access y
# ============================================================

def access_predicate(user_type, facility):
    return (user_type, facility) in ACCESS_RELATION


# ============================================================
# NUMBER THEORY
# ============================================================

def calculate_reference_code(facility):
    facility_code = FACILITY_CODES[facility]
    reference_code = facility_code % 10

    return facility_code, reference_code


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    return render_template(
        "index.html",
        user_types=sorted(USER_TYPES),
        facilities=sorted(FACILITIES),
        access_matrix=ACCESS_MATRIX
    )


# ============================================================
# EVALUATE ACCESS
# ============================================================

@app.route("/evaluate", methods=["POST"])
def evaluate():

    data = request.get_json()

    name = data.get("name", "").strip()
    user_type = data.get("user_type")
    facility = data.get("facility")
    verified = data.get("verified", False)

    if not name:
        return jsonify({
            "error": "Please enter a user name."
        }), 400


    # ========================================================
    # PROPOSITIONAL LOGIC
    # ========================================================

    P = user_type in USER_TYPES
    Q = facility in FACILITIES
    R = (user_type, facility) in ACCESS_RELATION

    S = False

    if P and Q:
        S = ACCESS_MATRIX[user_type][facility] == 1

    T = verified


    # ========================================================
    # BOOLEAN EXPRESSION
    # ACCESS = P ∧ Q ∧ R ∧ S ∧ T
    # ========================================================

    access_result = P and Q and R and S and T


    # ========================================================
    # PREDICATE LOGIC
    # ========================================================

    predicate_result = False

    if P and Q:
        predicate_result = access_predicate(
            user_type,
            facility
        )


    # ========================================================
    # MATRIX VALUE
    # ========================================================

    matrix_value = 0

    if P and Q:
        matrix_value = ACCESS_MATRIX[user_type][facility]


    # ========================================================
    # NUMBER THEORY
    # ========================================================

    facility_code = 0
    reference_code = 0

    if Q:
        facility_code, reference_code = (
            calculate_reference_code(facility)
        )


    # ========================================================
    # STORE ACCESS RECORD
    # ========================================================

    record = {
        "name": name,
        "user_type": user_type,
        "facility": facility,
        "access_result": access_result,
        "reference_code": reference_code
    }

    ACCESS_RECORDS.append(record)


    # ========================================================
    # FAILED CONDITIONS
    # ========================================================

    failed_conditions = []

    if not P:
        failed_conditions.append(
            "Invalid user classification"
        )

    if not Q:
        failed_conditions.append(
            "Invalid facility"
        )

    if not R:
        failed_conditions.append(
            "No valid access relation exists"
        )

    if not S:
        failed_conditions.append(
            "Access matrix denies permission"
        )

    if not T:
        failed_conditions.append(
            "User record was not manually verified"
        )


    # ========================================================
    # RETURN RESULT
    # ========================================================

    return jsonify({

        "name": name,
        "user_type": user_type,
        "facility": facility,

        "P": P,
        "Q": Q,
        "R": R,
        "S": S,
        "T": T,

        "access_result": access_result,

        "predicate_result": predicate_result,

        "matrix_value": matrix_value,

        "facility_code": facility_code,
        "reference_code": reference_code,

        "failed_conditions": failed_conditions
    })


# ============================================================
# GET ACCESS HISTORY
# ============================================================

@app.route("/records")
def get_records():

    return jsonify(ACCESS_RECORDS)


# ============================================================
# CLEAR ACCESS HISTORY
# ============================================================

@app.route("/clear-records", methods=["POST"])
def clear_records():

    ACCESS_RECORDS.clear()

    return jsonify({
        "message": "Access records cleared successfully."
    })


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":
    app.run(debug=True)
