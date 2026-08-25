# ============================================================
# LOGIN-BASED STUDENT ACCESS AND DATA MANAGEMENT SYSTEM
# MIDTERM PROJECT - CC 212 DISCRETE STRUCTURES
# ============================================================
#
# DISCRETE STRUCTURES CONCEPTS USED:
# 1. Propositional Logic
# 2. Predicate Logic and Quantifiers
# 3. Sets
# 4. Relations
# 5. Functions
# 6. Matrices
# 7. Number Theory / Modular Arithmetic
# 8. Proof by Direct Reasoning
#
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

# Set of possible roles
ROLES = {"Admin", "Staff", "Student"}

# Set of facilities
FACILITIES = {
    "Computer Laboratory",
    "Library",
    "Faculty Room",
    "Server Room",
    "Student Lounge"
}

# Sets classify which roles are allowed in each facility.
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
#
# A relation is represented using ordered pairs:
#
# (role, facility)
#
# Example:
# ("Student", "Library")
#
# means a Student is related to the Library because the
# Student is allowed to access it.
# ============================================================

ACCESS_RELATION = set()

for facility, allowed_roles in AUTHORIZED_ROLES.items():

    for role in allowed_roles:
        ACCESS_RELATION.add((role, facility))


# ============================================================
# 4. FUNCTIONS
# ============================================================
#
# A function maps one input to one output.
#
# user -> role
# facility -> matrix column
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
#
# Modular arithmetic is used here as a simple checksum.
#
# This is NOT intended to replace real password security.
# It demonstrates the use of modulo (%) from number theory.
# ============================================================

def modular_checksum(text):
    total = 0

    for character in text:
        total += ord(character)

    return total % 97


# ============================================================
# 6. PROPOSITIONAL LOGIC
# ============================================================
#
# Access rule:
#
# P = user exists
# Q = password is correct
# R = user's role is authorized
#
# Access is granted when:
#
# P AND Q AND R
#
# ============================================================

def login_logic(username, password):

    P = username in users

    if not P:
        return False

    Q = users[username]["password"] == password

    R = users[username]["role"] in ROLES

    # P AND Q AND R
    return P and Q and R


# ============================================================
# 7. PREDICATE LOGIC / QUANTIFIERS
# ============================================================
#
# EXISTS:
# There exists at least one role that can access the facility.
#
# FOR ALL:
# Every role in the authorization set is a valid role.
# ============================================================

def exists_authorized_role(facility):

    allowed_roles = AUTHORIZED_ROLES[facility]

    # EXISTS r such that r is allowed
    return any(
        role in allowed_roles
        for role in ROLES
    )


def all_roles_are_valid(facility):

    allowed_roles = AUTHORIZED_ROLES[facility]

    # FOR ALL r:
    # if r belongs to the authorization set,
    # r must belong to the set of valid roles.
    return all(
        role in ROLES
        for role in allowed_roles
    )


# ============================================================
# 8. ACCESS CONTROL MATRIX
# ============================================================
#
# Rows    = Roles
# Columns = Facilities
#
# 1 = Access allowed
# 0 = Access denied
#
#             Computer  Library  Faculty  Server  Lounge
# Admin           1        1        1       1       1
# Staff           1        1        1       0       1
# Student         1        1        0       0       1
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


def display_matrix():

    facilities = list(FACILITY_INDEX.keys())

    print("\n========== ACCESS CONTROL MATRIX ==========")

    print(
        f"{'Role':<12}",
        end=""
    )

    for facility in facilities:
        print(f"{facility[:12]:<15}", end="")

    print()

    print("-" * 85)

    for i in range(len(ROLE_LIST)):

        print(f"{ROLE_LIST[i]:<12}", end="")

        for value in ACCESS_MATRIX[i]:
            print(f"{value:<15}", end="")

        print()


# ============================================================
# 9. CHECK ACCESS USING THE MATRIX
# ============================================================

def matrix_access_check(role, facility):

    role_index = ROLE_LIST.index(role)
    facility_index = FACILITY_INDEX[facility]

    return ACCESS_MATRIX[role_index][facility_index] == 1


# ============================================================
# 10. DIRECT PROOF / LOGICAL REASONING
# ============================================================
#
# We prove the access rule by direct reasoning:
#
# If:
#   1. The user exists
#   2. The user is logged in
#   3. The user's role is authorized
#
# Then:
#   Access is granted.
#
# Otherwise:
#   Access is denied.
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
# 11. REGISTER USER
# ============================================================

def register():

    print("\n========== USER REGISTRATION ==========")

    username = input("Enter username: ").strip()

    if username in users:
        print("Username already exists.")
        return

    name = input("Enter full name: ").strip()
    password = input("Enter password: ").strip()
    user_id = input("Enter student/staff ID: ").strip()

    print("\nSelect role:")
    print("1. Student")
    print("2. Staff")

    choice = input("Enter choice: ")

    if choice == "1":
        role = "Student"

    elif choice == "2":
        role = "Staff"

    else:
        print("Invalid role.")
        return

    users[username] = {
        "name": name,
        "password": password,
        "id": user_id,
        "role": role
    }

    checksum = modular_checksum(password)

    print("\nRegistration successful!")
    print("Password checksum:", checksum)


# ============================================================
# 12. LOGIN
# ============================================================

def login():

    print("\n========== LOGIN ==========")

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if login_logic(username, password):

        print("\nLogin successful!")
        print("Welcome,", users[username]["name"])
        print("Role:", users[username]["role"])

        return username

    print("\nLogin failed.")
    print("Invalid username or password.")

    return None


# ============================================================
# 13. VIEW PROFILE
# ============================================================

def view_profile(username):

    user = users[username]

    print("\n========== MY PROFILE ==========")

    print("Username :", username)
    print("Name     :", user["name"])
    print("ID       :", user["id"])
    print("Role     :", user["role"])


# ============================================================
# 14. VIEW FACILITIES
# ============================================================

def view_facilities():

    print("\n========== FACILITIES ==========")

    for number, facility in enumerate(FACILITIES, start=1):

        print(number, ".", facility)


# ============================================================
# 15. CHECK FACILITY ACCESS
# ============================================================

def check_facility_access(username):

    role = get_user_role(username)

    facility_list = list(FACILITY_INDEX.keys())

    print("\n========== FACILITY ACCESS ==========")

    for number, facility in enumerate(facility_list, start=1):
        print(number, ".", facility)

    try:
        choice = int(input("\nChoose facility: "))

        facility = facility_list[choice - 1]

    except (ValueError, IndexError):

        print("Invalid facility.")
        return

    # Predicate logic checks
    exists = exists_authorized_role(facility)
    valid = all_roles_are_valid(facility)

    # Propositional logic
    relation = (role, facility) in ACCESS_RELATION

    # Matrix check
    matrix_result = matrix_access_check(role, facility)

    # Direct proof
    proof = prove_access_rule(username, facility)

    print("\n========== ACCESS RESULT ==========")

    if exists and valid and relation and matrix_result and proof:

        print("ACCESS GRANTED")
        print("User :", users[username]["name"])
        print("Role :", role)
        print("Facility :", facility)

    else:

        print("ACCESS DENIED")
        print("User :", users[username]["name"])
        print("Role :", role)
        print("Facility :", facility)


# ============================================================
# 16. SEARCH USERS
# ============================================================

def search_users():

    print("\n========== SEARCH USERS ==========")

    keyword = input(
        "Search username, name, ID, or role: "
    ).lower()

    found = False

    for username, user in users.items():

        if (
            keyword in username.lower()
            or keyword in user["name"].lower()
            or keyword in user["id"].lower()
            or keyword in user["role"].lower()
        ):

            print("\nUsername :", username)
            print("Name     :", user["name"])
            print("ID       :", user["id"])
            print("Role     :", user["role"])

            found = True

    if not found:
        print("\nNo matching user found.")


# ============================================================
# 17. VIEW ALL USERS
# ============================================================

def view_all_users():

    print("\n========== ALL USERS ==========")

    for username, user in users.items():

        print("--------------------------------")
        print("Username :", username)
        print("Name     :", user["name"])
        print("ID       :", user["id"])
        print("Role     :", user["role"])


# ============================================================
# 18. ADD USER - ADMIN
# ============================================================

def admin_add_user():

    print("\n========== ADD USER ==========")

    username = input("Username: ").strip()

    if username in users:

        print("Username already exists.")
        return

    name = input("Full name: ").strip()
    password = input("Password: ").strip()
    user_id = input("ID: ").strip()

    print("\n1. Student")
    print("2. Staff")

    choice = input("Role: ")

    if choice == "1":

        role = "Student"

    elif choice == "2":

        role = "Staff"

    else:

        print("Invalid role.")
        return

    users[username] = {
        "name": name,
        "password": password,
        "id": user_id,
        "role": role
    }

    print("User added successfully.")


# ============================================================
# 19. DELETE USER - ADMIN
# ============================================================

def delete_user():

    print("\n========== DELETE USER ==========")

    username = input("Username to delete: ").strip()

    if username == "admin":

        print("Administrator cannot be deleted.")
        return

    if username not in users:

        print("User not found.")
        return

    del users[username]

    print("User deleted successfully.")


# ============================================================
# 20. DISPLAY DISCRETE STRUCTURES CONCEPTS
# ============================================================

def show_project_concepts():

    print("\n==============================================")
    print("       DISCRETE STRUCTURES APPLICATION")
    print("==============================================")

    print("\nSETS")
    print("Roles =", ROLES)
    print("Facilities =", FACILITIES)

    print("\nRELATION")
    print("Sample role-facility relationships:")

    for relation in sorted(ACCESS_RELATION):

        print(relation)

    print("\nFUNCTION")
    print("User -> Role")

    for username, user in users.items():

        print(username, "->", user["role"])

    print("\nPREDICATE / QUANTIFIERS")

    for facility in FACILITY_INDEX:

        print(
            facility,
            "-> EXISTS authorized role:",
            exists_authorized_role(facility)
        )

        print(
            "   FOR ALL listed roles valid:",
            all_roles_are_valid(facility)
        )

    print("\nNUMBER THEORY")
    print(
        "Modular checksum example:",
        modular_checksum("student123")
    )

    print("\nACCESS MATRIX")

    display_matrix()

    print("\nLOGIC")

    print("Access rule:")
    print(
        "User Exists AND Role Valid AND "
        "Role-Facility Relation Exists"
    )

    print("\nPROOF IDEA")

    print(
        "If all required conditions are true, "
        "the system grants access."
    )

    print(
        "If at least one required condition is false, "
        "the system denies access."
    )


# ============================================================
# 21. ADMIN MENU
# ============================================================

def admin_menu(username):

    while True:

        print("\n================================")
        print("           ADMIN MENU")
        print("================================")

        print("1. View Profile")
        print("2. View All Users")
        print("3. Search Users")
        print("4. Add User")
        print("5. Delete User")
        print("6. Check Facility Access")
        print("7. View Access Matrix")
        print("8. View Discrete Structures Concepts")
        print("9. Logout")

        choice = input("\nEnter choice: ")

        if choice == "1":
            view_profile(username)

        elif choice == "2":
            view_all_users()

        elif choice == "3":
            search_users()

        elif choice == "4":
            admin_add_user()

        elif choice == "5":
            delete_user()

        elif choice == "6":
            check_facility_access(username)

        elif choice == "7":
            display_matrix()

        elif choice == "8":
            show_project_concepts()

        elif choice == "9":
            print("Logging out...")
            break

        else:
            print("Invalid choice.")


# ============================================================
# 22. STAFF MENU
# ============================================================

def staff_menu(username):

    while True:

        print("\n================================")
        print("           STAFF MENU")
        print("================================")

        print("1. View Profile")
        print("2. View Facilities")
        print("3. Check Facility Access")
        print("4. Search Users")
        print("5. View Access Matrix")
        print("6. View Discrete Structures Concepts")
        print("7. Logout")

        choice = input("\nEnter choice: ")

        if choice == "1":
            view_profile(username)

        elif choice == "2":
            view_facilities()

        elif choice == "3":
            check_facility_access(username)

        elif choice == "4":
            search_users()

        elif choice == "5":
            display_matrix()

        elif choice == "6":
            show_project_concepts()

        elif choice == "7":
            print("Logging out...")
            break

        else:
            print("Invalid choice.")


# ============================================================
# 23. STUDENT MENU
# ============================================================

def student_menu(username):

    while True:

        print("\n================================")
        print("          STUDENT MENU")
        print("================================")

        print("1. View Profile")
        print("2. View Facilities")
        print("3. Check Facility Access")
        print("4. View Discrete Structures Concepts")
        print("5. Logout")

        choice = input("\nEnter choice: ")

        if choice == "1":
            view_profile(username)

        elif choice == "2":
            view_facilities()

        elif choice == "3":
            check_facility_access(username)

        elif choice == "4":
            show_project_concepts()

        elif choice == "5":
            print("Logging out...")
            break

        else:
            print("Invalid choice.")


# ============================================================
# 24. MAIN PROGRAM
# ============================================================

def main():

    while True:

        print("\n")
        print("==============================================")
        print(" LOGIN-BASED STUDENT ACCESS AND")
        print(" DATA MANAGEMENT SYSTEM")
        print("==============================================")

        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":

            register()

        elif choice == "2":

            username = login()

            if username is not None:

                role = get_user_role(username)

                if role == "Admin":
                    admin_menu(username)

                elif role == "Staff":
                    staff_menu(username)

                elif role == "Student":
                    student_menu(username)

        elif choice == "3":

            print("\nThank you for using the system!")
            break

        else:

            print("Invalid choice.")


# ============================================================
# START PROGRAM
# ============================================================

main()
