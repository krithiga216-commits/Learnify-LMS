
document.addEventListener("DOMContentLoaded", () => {

    // Student and faculty selection
    const roleTabs = document.querySelectorAll(".auth-role-tab");
    const roleInput = document.getElementById("registerRole")
        || document.getElementById("loginRole");

    const facultyFields = document.getElementById("facultyFields");
    const facultyInputs = facultyFields
        ? facultyFields.querySelectorAll("input")
        : [];

    roleTabs.forEach(tab => {
        tab.addEventListener("click", () => {

            const selectedRole = tab.dataset.role;

            roleTabs.forEach(item => item.classList.remove("active"));
            tab.classList.add("active");

            if (roleInput) {
                roleInput.value = selectedRole;
            }

            if (facultyFields) {
                const showFaculty = selectedRole === "faculty";

                facultyFields.hidden = !showFaculty;

                facultyInputs.forEach(input => {
                    input.disabled = !showFaculty;
                    input.required = showFaculty;
                });
            }
        });
    });

    // Show and hide password
    document.querySelectorAll(".password-toggle").forEach(button => {
        button.addEventListener("click", () => {

            const target = document.getElementById(button.dataset.target);

            if (!target) return;

            const show = target.type === "password";
            target.type = show ? "text" : "password";

            button.innerHTML = show
                ? '<i class="fa-regular fa-eye-slash"></i>'
                : '<i class="fa-regular fa-eye"></i>';

            button.setAttribute(
                "aria-label",
                show ? "Hide password" : "Show password"
            );
        });
    });

    // Registration password validation
    const registerForm = document.getElementById("registerForm");

    if (registerForm) {
        registerForm.addEventListener("submit", event => {

            const password = document.getElementById("registerPassword");
            const confirm = document.getElementById("confirmPassword");
            const error = document.getElementById("passwordError");

            if (password.value !== confirm.value) {
                event.preventDefault();
                error.textContent = "Passwords do not match.";
                confirm.focus();
            } else {
                error.textContent = "";
            }
        });
    }

    // Password reset validation
    const resetForm = document.getElementById("resetPasswordForm");

    if (resetForm) {
        resetForm.addEventListener("submit", event => {

            const password = document.getElementById("newPassword");
            const confirm = document.getElementById("confirmNewPassword");
            const error = document.getElementById("passwordError");

            if (password.value !== confirm.value) {
                event.preventDefault();
                error.textContent = "Passwords do not match.";
                confirm.focus();
            } else {
                error.textContent = "";
            }
        });
    }

});
