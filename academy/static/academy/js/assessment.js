
document.addEventListener("DOMContentLoaded", function () {

    const sourceCode = document.getElementById("sourceCode");
    const clearButton = document.getElementById("clearCode");
    const characterCount = document.getElementById("codeCharacterCount");
    const codingForm = document.getElementById("codingForm");

    if (!sourceCode) return;

    function updateCharacterCount() {
        if (characterCount) {
            characterCount.textContent =
                sourceCode.value.length + " characters";
        }
    }

    sourceCode.addEventListener("input", updateCharacterCount);

    if (clearButton) {
        clearButton.addEventListener("click", function() {

            if (window.confirm("Clear the entire code editor?")) {
                sourceCode.value = "";
                updateCharacterCount();
                sourceCode.focus();
            }

        });
    }

    if (codingForm) {
        codingForm.addEventListener("submit", function(event) {

            if (!sourceCode.value.trim()) {
                event.preventDefault();
                alert("Please write your solution before submitting.");
                sourceCode.focus();
                return;
            }

            if (!window.confirm("Submit your coding solution for evaluation?")) {
                event.preventDefault();
            }

        });
    }

    updateCharacterCount();

});
