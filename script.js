const accessForm = document.getElementById("accessForm");

const emptyResult = document.getElementById("emptyResult");
const resultContent = document.getElementById("resultContent");

const decisionBox = document.getElementById("decisionBox");
const decisionIcon = document.getElementById("decisionIcon");
const decisionText = document.getElementById("decisionText");

const logicValues = document.getElementById("logicValues");

const predicateResult =
    document.getElementById("predicateResult");

const matrixResult =
    document.getElementById("matrixResult");

const numberTheory =
    document.getElementById("numberTheory");

const proofBox =
    document.getElementById("proofBox");

const historyList =
    document.getElementById("historyList");

const clearRecords =
    document.getElementById("clearRecords");


// ============================================================
// FORM SUBMISSION
// ============================================================

accessForm.addEventListener("submit", async function(event) {

    event.preventDefault();


    const name =
        document.getElementById("name").value;

    const userType =
        document.getElementById("userType").value;

    const facility =
        document.getElementById("facility").value;

    const verified =
        document.getElementById("verified").checked;


    const response = await fetch("/evaluate", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            name: name,

            user_type: userType,

            facility: facility,

            verified: verified

        })

    });


    const data = await response.json();


    if (data.error) {

        alert(data.error);

        return;

    }


    displayResult(data);

    loadRecords();

});


// ============================================================
// DISPLAY RESULT
// ============================================================

function displayResult(data) {


    emptyResult.classList.add("hidden");

    resultContent.classList.remove("hidden");


    // ========================================================
    // FINAL DECISION
    // ========================================================

    if (data.access_result) {

        decisionBox.classList.remove("denied");

        decisionIcon.textContent = "✓";

        decisionText.textContent =
            "ACCESS GRANTED";

    }

    else {

        decisionBox.classList.add("denied");

        decisionIcon.textContent = "✕";

        decisionText.textContent =
            "ACCESS DENIED";

    }


    // ========================================================
    // PROPOSITIONAL LOGIC
    // ========================================================

    logicValues.innerHTML = "";


    const propositions = [

        ["P: Valid User Type", data.P],

        ["Q: Valid Facility", data.Q],

        ["R: Access Relation", data.R],

        ["S: Matrix Permission", data.S],

        ["T: Record Verified", data.T]

    ];


    propositions.forEach(function(item) {

        const badge =
            document.createElement("div");


        badge.classList.add("logic-badge");


        if (item[1]) {

            badge.classList.add("logic-true");

            badge.textContent =
                item[0] + " = TRUE";

        }

        else {

            badge.classList.add("logic-false");

            badge.textContent =
                item[0] + " = FALSE";

        }


        logicValues.appendChild(badge);

    });


    // ========================================================
    // PREDICATE LOGIC
    // ========================================================

    predicateResult.innerHTML = `

        <strong>A(x, y):</strong>
        x is allowed to access y

        <br><br>

        <strong>
        A(${data.user_type}, ${data.facility})
        </strong>

        =

        <strong>
        ${data.predicate_result}
        </strong>

    `;


    // ========================================================
    // ACCESS MATRIX
    // ========================================================

    matrixResult.innerHTML = `

        Matrix Value = ${data.matrix_value}

        <br>

        <small>

        ${data.matrix_value === 1
            ? "1 = ACCESS ALLOWED"
            : "0 = ACCESS DENIED"}

        </small>

    `;


    // ========================================================
    // NUMBER THEORY
    // ========================================================

    numberTheory.innerHTML = `

        Facility Code:
        <strong>${data.facility_code}</strong>

        <br>

        ${data.facility_code} mod 10

        =

        <strong>${data.reference_code}</strong>

        <br><br>

        Access Reference Code:
        <strong>${data.reference_code}</strong>

    `;


    // ========================================================
    // LOGICAL EXPLANATION
    // ========================================================

    if (data.access_result) {

        proofBox.innerHTML = `

            <h3>Logical Explanation</h3>

            <p>

            All propositions P, Q, R, S, and T are TRUE.

            <br><br>

            Therefore:

            <br>

            <strong>
            True ∧ True ∧ True ∧ True ∧ True = True
            </strong>

            <br><br>

            Since all conditions are satisfied,
            access is granted.

            </p>

        `;

    }

    else {

        let failedList = "";


        data.failed_conditions.forEach(function(condition) {

            failedList += `<li>${condition}</li>`;

        });


        proofBox.innerHTML = `

            <h3>Logical Explanation</h3>

            <p>

            Access was denied because one or more
            logical conditions are FALSE.

            </p>

            <br>

            <ul>

                ${failedList}

            </ul>

            <br>

            <strong>

            Since at least one proposition is FALSE:

            <br>

            P ∧ Q ∧ R ∧ S ∧ T = FALSE

            </strong>

        `;

    }


    // Scroll to result

    resultContent.scrollIntoView({

        behavior: "smooth",

        block: "center"

    });

}


// ============================================================
// LOAD RECORDS
// ============================================================

async function loadRecords() {

    const response =
        await fetch("/records");

    const records =
        await response.json();


    historyList.innerHTML = "";


    if (records.length === 0) {

        historyList.innerHTML = `

            <div class="no-history">

                No access records yet.

            </div>

        `;

        return;

    }


    records.forEach(function(record, index) {

        const item =
            document.createElement("div");


        item.classList.add("history-item");


        const result =
            record.access_result
                ? "ACCESS GRANTED"
                : "ACCESS DENIED";


        item.innerHTML = `

            <strong>
                #${index + 1}
            </strong>

            <br>

            Name:
            ${record.name}

            <br>

            User Type:
            ${record.user_type}

            <br>

            Facility:
            ${record.facility}

            <br>

            Decision:
            <strong>
                ${result}
            </strong>

            <br>

            Reference Code:
            ${record.reference_code}

        `;


        historyList.appendChild(item);

    });

}


// ============================================================
// CLEAR RECORDS
// ============================================================

clearRecords.addEventListener(
    "click",
    async function() {


        const confirmClear =
            confirm(
                "Are you sure you want to clear all access records?"
            );


        if (!confirmClear) {

            return;

        }


        await fetch(
            "/clear-records",
            {
                method: "POST"
            }
        );


        loadRecords();

    }
);


// ============================================================
// LOAD HISTORY WHEN PAGE OPENS
// ============================================================

loadRecords();
