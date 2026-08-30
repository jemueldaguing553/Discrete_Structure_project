# ============================================================
# LOGIC-BASED STUDENT ACCESS AND DATA MANAGEMENT SYSTEM
# Discrete Structures Midterm Project
#
# Terminal-Based Application
#
# Concepts Used:
# 1. Sets
# 2. Relations
# 3. Propositional Logic
# 4. Predicate Logic
# 5. Boolean Expressions
# 6. Matrices
# 7. Number Theory (Modular Arithmetic)
# ============================================================


# ============================================================
# SETS
#
# Sets are used to classify the different users
# and available facilities in the system.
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
#
# ACCESS_RELATION represents the relationship between
# user types and facilities.
#
# Example:
# ("Student", "Library")
#
# This means:
# Student is related to Library through an allowed
# access relationship.
# ============================================================

ACCESS_RELATION = {

    # Student permissions
    ("Student", "Library"),
    ("Student", "Computer Laboratory"),

    # Faculty permissions
    ("Faculty", "Library"),
    ("Faculty", "Computer Laboratory"),
    ("Faculty", "Faculty Room"),
    ("Faculty", "Registrar Office"),
    ("Faculty", "Research Room"),

    # Staff permissions
    ("Staff", "Library"),
    ("Staff", "Registrar Office"),

    # Visitor permissions
    ("Visitor", "Library"),

    # Authorized User permissions
    ("Authorized User", "Library"),
    ("Authorized User", "Computer Laboratory"),
    ("Authorized User", "Research Room")

    # Restricted User has no access permissions
}


# ============================================================
# ACCESS MATRIX
#
# Matrix representation of access permissions.
#
# 1 = Access Allowed
# 0 = Access Denied
#
# The matrix represents the same access permissions
# found in ACCESS_RELATION.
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
# FACILITY NUMBERS
#
# Used for the Number Theory feature.
# Each facility has a numerical code.
# ============================================================

FACILITY_CODES = {
    "Library": 101,
    "Computer Laboratory": 102,
    "Faculty Room": 103,
    "Registrar Office": 104,
    "Research Room": 105
}


# ============================================================
# DATA MANAGEMENT
#
# Stores access records while the program is running.
# ============================================================

ACCESS_RECORDS = []


# ============================================================
# DISPLAY FUNCTIONS
# ============================================================

def print_line():
    print("=" * 75)


def print_small_line():
    print("-" * 75)


def print_title(text):

    print()
    print_line()
    print(text.center(75))
    print_line()


def pause():
    input("\nPress Enter to continue...")


# ============================================================
# DISPLAY SYSTEM INTRODUCTION
# ============================================================

def display_introduction():

    print_title(
        "LOGIC-BASED STUDENT ACCESS AND DATA MANAGEMENT SYSTEM"
    )

    print("Discrete Structures Midterm Project\n")

    print("This program determines whether a user is allowed")
    print("to access a facility using mathematical logic and")
    print("discrete structures concepts.")

    print("\nConcepts Demonstrated:")

    print("  • Sets")
    print("  • Relations")
    print("  • Propositional Logic")
    print("  • Predicate Logic")
    print("  • Boolean Expressions")
    print("  • Access Matrices")
    print("  • Modular Arithmetic")


# ============================================================
# DISPLAY USER TYPES
# ============================================================

def display_user_types():

    user_list = sorted(USER_TYPES)

    print("\nUSER CLASSIFICATIONS")
    print_small_line()

    for number, user in enumerate(user_list, start=1):
        print(f"[{number}] {user}")

    return user_list


# ============================================================
# DISPLAY FACILITIES
# ============================================================

def display_facilities():

    facility_list = sorted(FACILITIES)

    print("\nAVAILABLE FACILITIES")
    print_small_line()

    for number, facility in enumerate(facility_list, start=1):
        print(f"[{number}] {facility}")

    return facility_list


# ============================================================
# MANUAL USER TYPE SELECTION
# ============================================================

def choose_user_type():

    user_list = display_user_types()

    while True:

        try:

            choice = int(
                input("\nSelect User Classification: ")
            )

            if 1 <= choice <= len(user_list):
                return user_list[choice - 1]

            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a number.")


# ============================================================
# MANUAL FACILITY SELECTION
# ============================================================

def choose_facility():

    facility_list = display_facilities()

    while True:

        try:

            choice = int(
                input("\nSelect Facility: ")
            )

            if 1 <= choice <= len(facility_list):
                return facility_list[choice - 1]

            else:
                print("Invalid selection.")

        except ValueError:
            print("Please enter a number.")


# ============================================================
# PREDICATE LOGIC
#
# Predicate:
#
# A(x, y):
# x is allowed to access y
#
# Example:
#
# A(Student, Library) = True
# A(Student, Faculty Room) = False
# ============================================================

def access_predicate(user_type, facility):

    return (user_type, facility) in ACCESS_RELATION


# ============================================================
# NUMBER THEORY
#
# Modular Arithmetic:
#
# Access Reference = Facility Code mod 10
#
# This creates a simple verification/reference number
# for the selected facility.
# ============================================================

def calculate_reference_code(facility):

    facility_code = FACILITY_CODES[facility]

    reference_code = facility_code % 10

    return facility_code, reference_code


# ============================================================
# ACCESS EVALUATION
#
# This is the main logic of the system.
# ============================================================

def evaluate_access():

    print_title("MANUAL ACCESS EVALUATION")

    print("Please enter the required information.\n")

    name = input("Enter User Name: ").strip()

    # Prevent empty name
    while name == "":
        print("Name cannot be empty.")
        name = input("Enter User Name: ").strip()

    # Manual classification
    user_type = choose_user_type()

    # Manual facility selection
    facility = choose_facility()

    print("\nMANUAL RECORD VERIFICATION")

    verification = input(
        "Is the user's record verified? (yes/no): "
    ).strip().lower()

    verified = verification == "yes"


    # ========================================================
    # PROPOSITIONAL LOGIC
    #
    # P = User classification is valid
    # Q = Facility is valid
    # R = User and facility have an access relation
    # S = Access matrix allows permission
    # T = User record is verified
    # ========================================================

    P = user_type in USER_TYPES

    Q = facility in FACILITIES

    R = (user_type, facility) in ACCESS_RELATION

    S = ACCESS_MATRIX[user_type][facility] == 1

    T = verified


    # ========================================================
    # BOOLEAN EXPRESSION
    #
    # ACCESS = P ∧ Q ∧ R ∧ S ∧ T
    #
    # In Python:
    #
    # ACCESS = P and Q and R and S and T
    # ========================================================

    access_result = P and Q and R and S and T


    # ========================================================
    # PREDICATE LOGIC
    #
    # A(user_type, facility)
    # ========================================================

    predicate_result = access_predicate(
        user_type,
        facility
    )


    # ========================================================
    # MATRIX VALUE
    # ========================================================

    matrix_value = ACCESS_MATRIX[user_type][facility]


    # ========================================================
    # NUMBER THEORY
    #
    # Modular Arithmetic
    # ========================================================

    facility_code, reference_code = (
        calculate_reference_code(facility)
    )


    # ========================================================
    # STORE DATA RECORD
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
    # DISPLAY RESULT
    # ========================================================

    display_access_result(
        name,
        user_type,
        facility,
        P,
        Q,
        R,
        S,
        T,
        access_result,
        predicate_result,
        matrix_value,
        facility_code,
        reference_code
    )


# ============================================================
# DISPLAY COMPLETE ACCESS RESULT
# ============================================================

def display_access_result(
    name,
    user_type,
    facility,
    P,
    Q,
    R,
    S,
    T,
    access_result,
    predicate_result,
    matrix_value,
    facility_code,
    reference_code
):

    print_title("LOGICAL ACCESS DECISION")

    print("ACCESS REQUEST INFORMATION")
    print_small_line()

    print(f"User Name          : {name}")
    print(f"User Classification: {user_type}")
    print(f"Requested Facility : {facility}")


    # ========================================================
    # PROPOSITIONAL LOGIC DISPLAY
    # ========================================================

    print("\n")
    print("1. PROPOSITIONAL LOGIC")
    print_small_line()

    print(f"P = Valid User Classification : {P}")
    print(f"Q = Valid Facility            : {Q}")
    print(f"R = Access Relation Exists    : {R}")
    print(f"S = Matrix Permission         : {S}")
    print(f"T = Record Verified           : {T}")


    # ========================================================
    # BOOLEAN EXPRESSION DISPLAY
    # ========================================================

    print("\n")
    print("2. BOOLEAN EXPRESSION")
    print_small_line()

    print("Formula:")

    print("\nACCESS = P ∧ Q ∧ R ∧ S ∧ T")

    print("\nSubstitution:")

    print(
        f"ACCESS = {P} ∧ {Q} ∧ {R} ∧ {S} ∧ {T}"
    )

    print("\nBoolean Result:")

    print(f"ACCESS = {access_result}")


    # ========================================================
    # PREDICATE LOGIC DISPLAY
    # ========================================================

    print("\n")
    print("3. PREDICATE LOGIC")
    print_small_line()

    print("Predicate:")

    print("\nA(x, y): x is allowed to access y")

    print("\nSubstitution:")

    print(
        f"A({user_type}, {facility}) = {predicate_result}"
    )


    # ========================================================
    # RELATION DISPLAY
    # ========================================================

    print("\n")
    print("4. RELATION")
    print_small_line()

    ordered_pair = (
        f"({user_type}, {facility})"
    )

    print(f"Ordered Pair: {ordered_pair}")

    if R:
        print(
            f"{ordered_pair} ∈ ACCESS_RELATION"
        )
        print("Result: A valid access relationship exists.")

    else:
        print(
            f"{ordered_pair} ∉ ACCESS_RELATION"
        )
        print("Result: No valid access relationship exists.")


    # ========================================================
    # MATRIX DISPLAY
    # ========================================================

    print("\n")
    print("5. ACCESS MATRIX")
    print_small_line()

    print(
        f"Matrix[{user_type}][{facility}] = {matrix_value}"
    )

    if matrix_value == 1:
        print("Matrix Meaning: ACCESS ALLOWED")

    else:
        print("Matrix Meaning: ACCESS DENIED")


    # ========================================================
    # NUMBER THEORY DISPLAY
    # ========================================================

    print("\n")
    print("6. NUMBER THEORY - MODULAR ARITHMETIC")
    print_small_line()

    print(f"Facility Numerical Code = {facility_code}")

    print(
        f"{facility_code} mod 10 = {reference_code}"
    )

    print(
        f"Access Reference Code = {reference_code}"
    )


    # ========================================================
    # FINAL DECISION
    # ========================================================

    print("\n")
    print_line()

    if access_result:

        print(
            "FINAL RESULT: ACCESS GRANTED".center(75)
        )

    else:

        print(
            "FINAL RESULT: ACCESS DENIED".center(75)
        )

    print_line()


    # ========================================================
    # LOGICAL EXPLANATION / PROOF
    # ========================================================

    print("\nLOGICAL EXPLANATION")
    print_small_line()

    if access_result:

        print(
            "All propositions P, Q, R, S, and T are TRUE."
        )

        print(
            "Therefore:"
        )

        print(
            "True ∧ True ∧ True ∧ True ∧ True = True"
        )

        print(
            "\nSince all conditions are satisfied, "
            "the user is granted access."
        )

        print(
            "The relation and matrix also agree that "
            "permission is allowed."
        )

    else:

        print(
            "The access decision is FALSE because at least "
            "one condition is not satisfied."
        )

        print("\nFailed Condition(s):")

        if not P:
            print("- Invalid user classification")

        if not Q:
            print("- Invalid facility")

        if not R:
            print("- No access relation exists")

        if not S:
            print("- Access matrix denies permission")

        if not T:
            print("- User record was not verified")

        print(
            "\nIn Boolean conjunction, if at least one "
            "proposition is FALSE:"
        )

        print(
            "P ∧ Q ∧ R ∧ S ∧ T = False"
        )

        print(
            "\nTherefore, access is denied."
        )


# ============================================================
# VIEW SETS
# ============================================================

def view_sets():

    print_title("SETS USED IN THE SYSTEM")

    print("SET A = USER TYPES")
    print_small_line()

    print("{")

    for user in sorted(USER_TYPES):
        print(f"   {user}")

    print("}")

    print("\n")

    print("SET B = FACILITIES")
    print_small_line()

    print("{")

    for facility in sorted(FACILITIES):
        print(f"   {facility}")

    print("}")


# ============================================================
# VIEW ACCESS RELATION
# ============================================================

def view_relation():

    print_title("ACCESS RELATION")

    print(
        "The relation consists of ordered pairs (x, y)"
    )

    print(
        "where x is a user classification and y is a facility."
    )

    print()

    for user_type, facility in sorted(ACCESS_RELATION):

        print(
            f"({user_type}, {facility})"
        )


# ============================================================
# VIEW ACCESS MATRIX
# ============================================================

def view_matrix():

    print_title("ACCESS PERMISSION MATRIX")

    facility_list = sorted(FACILITIES)

    print(
        f"{'USER TYPE':<22}",
        end=""
    )

    for facility in facility_list:
        print(
            f"{facility[:10]:<12}",
            end=""
        )

    print()

    print_small_line()

    for user_type in sorted(USER_TYPES):

        print(
            f"{user_type:<22}",
            end=""
        )

        for facility in facility_list:

            value = ACCESS_MATRIX[user_type][facility]

            print(
                f"{value:<12}",
                end=""
            )

        print()

    print("\n1 = Access Allowed")
    print("0 = Access Denied")


# ============================================================
# VIEW ACCESS RECORDS
# ============================================================

def view_records():

    print_title("ACCESS DATA RECORDS")

    if len(ACCESS_RECORDS) == 0:

        print("No access records have been created.")

        return


    for number, record in enumerate(
        ACCESS_RECORDS,
        start=1
    ):

        print(f"\nRECORD #{number}")

        print_small_line()

        print(
            f"Name        : {record['name']}"
        )

        print(
            f"Classification: {record['user_type']}"
        )

        print(
            f"Facility    : {record['facility']}"
        )

        if record["access_result"]:

            print(
                "Decision    : ACCESS GRANTED"
            )

        else:

            print(
                "Decision    : ACCESS DENIED"
            )

        print(
            f"Reference Code: {record['reference_code']}"
        )


# ============================================================
# CLEAR RECORDS
# ============================================================

def clear_records():

    if len(ACCESS_RECORDS) == 0:

        print("\nThere are no records to clear.")

        return

    confirmation = input(
        "\nAre you sure you want to clear all records? (yes/no): "
    ).lower()

    if confirmation == "yes":

        ACCESS_RECORDS.clear()

        print("\nAll access records have been cleared.")

    else:

        print("\nOperation cancelled.")


# ============================================================
# MAIN MENU
# ============================================================

def main():

    while True:

        print_title(
            "LOGIC-BASED STUDENT ACCESS AND DATA MANAGEMENT SYSTEM"
        )

        print("MAIN MENU\n")

        print("[1] Evaluate Access Request")

        print("[2] View Sets")

        print("[3] View Access Relation")

        print("[4] View Access Matrix")

        print("[5] View Access Records")

        print("[6] Clear Access Records")

        print("[7] Exit")

        print()

        choice = input(
            "Select an option: "
        )


        # ====================================================
        # MENU OPTIONS
        # ====================================================

        if choice == "1":

            evaluate_access()

            pause()


        elif choice == "2":

            view_sets()

            pause()


        elif choice == "3":

            view_relation()

            pause()


        elif choice == "4":

            view_matrix()

            pause()


        elif choice == "5":

            view_records()

            pause()


        elif choice == "6":

            clear_records()

            pause()


        elif choice == "7":

            print_title("PROGRAM TERMINATED")

            print(
                "Thank you for using the Logic-Based Student "
                "Access and Data Management System."
            )

            break


        else:

            print(
                "\nInvalid option. Please select from 1 to 7."
            )

            pause()


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":
    display_introduction()

    pause()

    main()
