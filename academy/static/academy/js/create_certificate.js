
document.addEventListener("DOMContentLoaded", function () {

    const page = document.getElementById("certificatePage");

    if (!page) return;

    // Elements
    const courseSelect = document.getElementById("course");
    const studentSelect = document.getElementById("student");

    const certificateForm = document.getElementById("certificateForm");
    const issueButton = document.getElementById("issueButton");

    const loadingMessage = document.getElementById("loadingMessage");
    const studentStatus = document.getElementById("studentStatus");

    const statusAvatar = document.getElementById("statusAvatar");
    const statusStudentName = document.getElementById("statusStudentName");
    const statusStudentEmail = document.getElementById("statusStudentEmail");

    const statusPill = document.getElementById("statusPill");
    const statusMessage = document.getElementById("statusMessage");
    const eligibilityReasons = document.getElementById("eligibilityReasons");

    const studentHint = document.getElementById("studentHint");
    const errorMessage = document.getElementById("errorMessage");

    const previewStudent = document.getElementById("previewStudent");
    const previewCourse = document.getElementById("previewCourse");

    const studentsUrl = page.dataset.studentsUrl;

    let students = [];
    let selectedStudent = null;


    // Show error
    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.hidden = false;
    }


    // Hide error
    function clearError() {
        errorMessage.textContent = "";
        errorMessage.hidden = true;
    }


    // Reset student selection
    function resetStudentSelection() {

        students = [];
        selectedStudent = null;

        studentSelect.innerHTML = `
            <option value="">Select a course first</option>
        `;

        studentSelect.disabled = true;

        studentStatus.hidden = true;
        issueButton.disabled = true;

        previewStudent.textContent = "Student Name";

        eligibilityReasons.innerHTML = "";

        clearError();
    }


    // Update certificate preview
    function updatePreview(studentName, courseName) {

        previewStudent.textContent = studentName || "Student Name";

        previewCourse.textContent = courseName || "Course Name";
    }


    // Update status pill
    function updateStatusPill(text, className) {

        statusPill.textContent = text;

        statusPill.className = "status-pill";

        if (className) {
            statusPill.classList.add(className);
        }
    }


    // Display eligibility reasons
    function displayReasons(reasons, eligible) {

        eligibilityReasons.innerHTML = "";

        if (eligible) {

            const item = document.createElement("div");

            item.className = "eligibility-item passed";
            item.textContent = "All certificate requirements have been satisfied.";

            eligibilityReasons.appendChild(item);

            return;
        }

        if (!Array.isArray(reasons) || reasons.length === 0) {

            const item = document.createElement("div");

            item.className = "eligibility-item";
            item.textContent = "The student has not met all certificate requirements.";

            eligibilityReasons.appendChild(item);

            return;
        }

        reasons.forEach(function (reason) {

            const item = document.createElement("div");

            item.className = "eligibility-item";
            item.textContent = String(reason);

            eligibilityReasons.appendChild(item);

        });
    }


    // Display selected student
    function displayStudent(student) {

        selectedStudent = student;

        if (!student) {

            studentStatus.hidden = true;
            issueButton.disabled = true;

            updatePreview(
                "Student Name",
                courseSelect.options[courseSelect.selectedIndex]?.text
            );

            return;
        }

        studentStatus.hidden = false;

        const name = student.name || "Student";
        const email = student.email || "No email available";

        statusStudentName.textContent = name;
        statusStudentEmail.textContent = email;

        statusAvatar.textContent = name
            .split(" ")
            .filter(Boolean)
            .slice(0, 2)
            .map(part => part.charAt(0).toUpperCase())
            .join("");

        const courseName =
            courseSelect.options[courseSelect.selectedIndex]?.text || "Course Name";

        updatePreview(name, courseName);

        if (student.already_issued) {

            updateStatusPill("Already Issued", "issued");

            statusMessage.textContent =
                "A certificate has already been issued to this student for this course.";

            displayReasons([], false);

            issueButton.disabled = true;

            return;
        }

        if (student.eligible) {

            updateStatusPill("Eligible", "eligible");

            statusMessage.textContent =
                "This student has completed the required activities and is eligible for a certificate.";

            displayReasons([], true);

            issueButton.disabled = false;

        } else {

            updateStatusPill("Not Eligible", "ineligible");

            statusMessage.textContent =
                "The student must complete the following requirements before a certificate can be issued.";

            displayReasons(student.reasons, false);

            issueButton.disabled = true;
        }
    }


    // Load enrolled students for selected course
    async function loadStudents(courseId) {

        resetStudentSelection();

        if (!courseId) return;

        if (!studentsUrl) {
            showError("Student loading URL is missing. Check your Django template.");
            return;
        }

        loadingMessage.hidden = false;

        studentSelect.disabled = true;

        studentSelect.innerHTML = `
            <option value="">Loading students...</option>
        `;

        try {

            const url = new URL(studentsUrl, window.location.origin);

            url.searchParams.set("course_id", courseId);

            const response = await fetch(url.toString(), {
                method: "GET",
                headers: {
                    "X-Requested-With": "XMLHttpRequest",
                    "Accept": "application/json"
                },
                credentials: "same-origin"
            });

            if (!response.ok) {
                throw new Error(
                    "Unable to load students. Server returned " + response.status
                );
            }

            const data = await response.json();

            if (!Array.isArray(data.students)) {
                throw new Error("The server returned an invalid student list.");
            }

            students = data.students;

            studentSelect.innerHTML = `
                <option value="">Choose a student</option>
            `;

            if (students.length === 0) {

                studentSelect.innerHTML = `
                    <option value="">No enrolled students found</option>
                `;

                studentSelect.disabled = true;

                studentHint.textContent =
                    "No students are enrolled in this course yet.";

                return;
            }

            students.forEach(function (student) {

                const option = document.createElement("option");

                option.value = student.id;

                option.textContent =
                    student.name + (student.email ? " — " + student.email : "");

                studentSelect.appendChild(option);

            });

            studentSelect.disabled = false;

            studentHint.textContent =
                students.length + " enrolled student(s) found.";

        } catch (error) {

            console.error("Student loading error:", error);

            studentSelect.innerHTML = `
                <option value="">Unable to load students</option>
            `;

            studentSelect.disabled = true;

            studentHint.textContent = "Please try selecting the course again.";

            showError(error.message || "Something went wrong while loading students.");

        } finally {

            loadingMessage.hidden = true;

        }
    }


    // Course selection
    courseSelect.addEventListener("change", function () {

        clearError();

        const courseId = this.value;

        const courseName =
            this.options[this.selectedIndex]?.text || "Course Name";

        updatePreview("Student Name", courseName);

        loadStudents(courseId);

    });


    // Student selection
    studentSelect.addEventListener("change", function () {

        clearError();

        const studentId = this.value;

        if (!studentId) {

            displayStudent(null);

            return;
        }

        const student = students.find(function (item) {

            return String(item.id) === String(studentId);

        });

        displayStudent(student);

    });


    // Form submission validation
    certificateForm.addEventListener("submit", function (event) {

        clearError();

        const courseId = courseSelect.value;
        const studentId = studentSelect.value;

        if (!courseId) {

            event.preventDefault();

            showError("Please select a course.");

            courseSelect.focus();

            return;
        }

        if (!studentId || !selectedStudent) {

            event.preventDefault();

            showError("Please select a student.");

            studentSelect.focus();

            return;
        }

        if (!selectedStudent.eligible) {

            event.preventDefault();

            showError("This student is not eligible for a certificate.");

            return;
        }

        if (selectedStudent.already_issued) {

            event.preventDefault();

            showError("A certificate has already been issued to this student.");

            return;
        }

        const confirmed = window.confirm(
            "Are you sure you want to issue a certificate to " +
            selectedStudent.name + "?"
        );

        if (!confirmed) {

            event.preventDefault();

            return;
        }

        issueButton.disabled = true;

        issueButton.querySelector("span:first-child").textContent =
            "Issuing Certificate...";

    });

});
