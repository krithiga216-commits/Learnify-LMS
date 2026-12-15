
document.addEventListener("DOMContentLoaded", function () {

    const approvalForms = document.querySelectorAll(".approval-form");

    approvalForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const action = form.dataset.action;

            let message = "";

            if (action === "approve") {
                message = "Are you sure you want to approve this faculty account?";
            }

            if (action === "reject") {
                message = "Are you sure you want to reject this faculty account?";
            }

            if (message && !window.confirm(message)) {
                event.preventDefault();
            }

        });

    });

});
