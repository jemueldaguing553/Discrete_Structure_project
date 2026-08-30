// =========================================================
// LOGIN / REGISTER SWITCH
// =========================================================

function showRegister() {

    const login = document.getElementById("loginForm");
    const register = document.getElementById("registerForm");

    if (login && register) {
        login.classList.remove("active");
        register.classList.add("active");
    }
}


function showLogin() {

    const login = document.getElementById("loginForm");
    const register = document.getElementById("registerForm");

    if (login && register) {
        register.classList.remove("active");
        login.classList.add("active");
    }
}


// =========================================================
// DASHBOARD NAVIGATION
// =========================================================

function showSection(sectionId) {

    const sections =
        document.querySelectorAll(".content-section");

    const navItems =
        document.querySelectorAll(".nav-item");


    sections.forEach(function(section) {

        section.classList.remove("active");

    });


    navItems.forEach(function(item) {

        item.classList.remove("active");

    });


    const selectedSection =
        document.getElementById(sectionId);


    if (selectedSection) {

        selectedSection.classList.add("active");

    }


    event.currentTarget.classList.add("active");


    // Change page title

    const pageTitle =
        document.getElementById("pageTitle");


    if (pageTitle) {

        const titles = {

            dashboard: "Dashboard",

            profile: "My Profile",

            facilities: "Facilities",

            access: "Facility Access",

            matrix: "Access Control Matrix",

            users: "User Management",

            search: "Search Users",

            concepts: "Discrete Structures"

        };


        pageTitle.textContent =
            titles[sectionId] || "Dashboard";

    }

}


// =========================================================
// ACCESS CHECK
// =========================================================

document.addEventListener(
    "DOMContentLoaded",
    function() {

        const accessForm =
            document.getElementById("accessForm");


        if (accessForm) {

            accessForm.addEventListener(
                "submit",
                function(event) {

                    event.preventDefault();


                    const formData =
                        new FormData(accessForm);


                    fetch("/check-access", {

                        method: "POST",

                        body: formData

                    })

                    .then(response => response.json())

                    .then(data => {

                        const result =
                            document.getElementById(
                                "accessResult"
                            );


                        if (data.success) {

                            result.innerHTML = `

                                <div class="result-granted">

                                    <h3>
                                        <i class="fa-solid fa-circle-check"></i>
                                        ${data.message}
                                    </h3>

                                    <p>
                                        <strong>User:</strong>
                                        ${data.user}
                                    </p>

                                    <p>
                                        <strong>Role:</strong>
                                        ${data.role}
                                    </p>

                                    <p>
                                        <strong>Facility:</strong>
                                        ${data.facility}
                                    </p>

                                    <div class="logic-results">

                                        <p>
                                            EXISTS authorized role:
                                            ${data.exists ? "True" : "False"}
                                        </p>

                                        <p>
                                            All roles valid:
                                            ${data.valid ? "True" : "False"}
                                        </p>

                                        <p>
                                            Relation exists:
                                            ${data.relation ? "True" : "False"}
                                        </p>

                                        <p>
                                            Matrix access:
                                            ${data.matrix ? "True" : "False"}
                                        </p>

                                        <p>
                                            Direct proof:
                                            ${data.proof ? "True" : "False"}
                                        </p>

                                    </div>

                                </div>

                            `;

                        }

                        else {

                            result.innerHTML = `

                                <div class="result-denied">

                                    <h3>
                                        <i class="fa-solid fa-circle-xmark"></i>
                                        ${data.message}
                                    </h3>

                                    <p>
                                        Facility:
                                        ${data.facility || ""}
                                    </p>

                                </div>

                            `;

                        }

                    })

                    .catch(error => {

                        console.error(error);

                    });

                }
            );

        }

    }
);


// =========================================================
// SEARCH USERS
// =========================================================

function searchUsers() {

    const input =
        document.getElementById("userSearch");

    const filter =
        input.value.toLowerCase();

    const table =
        document.getElementById("searchTable");

    if (!table) return;


    const rows =
        table.querySelectorAll("tbody tr");


    rows.forEach(function(row) {

        const text =
            row.textContent.toLowerCase();


        if (text.includes(filter)) {

            row.style.display = "";

        }

        else {

            row.style.display = "none";

        }

    });

}


// =========================================================
// ADD USER MODAL
// =========================================================

function openAddUser() {

    const modal =
        document.getElementById("addUserModal");


    if (modal) {

        modal.classList.add("active");

    }

}


function closeAddUser() {

    const modal =
        document.getElementById("addUserModal");


    if (modal) {

        modal.classList.remove("active");

    }

}


// Close modal when clicking outside

window.addEventListener(
    "click",
    function(event) {

        const modal =
            document.getElementById("addUserModal");


        if (
            modal &&
            event.target === modal
        ) {

            modal.classList.remove("active");

        }

    }
);
