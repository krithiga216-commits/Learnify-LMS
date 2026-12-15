
document.addEventListener("DOMContentLoaded", function () {

    const questionCards = Array.from(
        document.querySelectorAll(".quiz-question-card")
    );

    const prevButton = document.getElementById("prevQuestion");
    const nextButton = document.getElementById("nextQuestion");
    const submitButton = document.getElementById("submitQuiz");

    const currentQuestionText = document.getElementById("currentQuestion");
    const progressPercent = document.getElementById("progressPercent");
    const progressFill = document.getElementById("progressFill");

    const navigatorButtons = Array.from(
        document.querySelectorAll(".quiz-number-btn")
    );

    const quizForm = document.getElementById("quizForm");

    if (!questionCards.length) {
        return;
    }

    let currentIndex = 0;

    const totalQuestions = questionCards.length;


    // Check whether a question has an answer.
    function isAnswered(index) {

        return Boolean(
            questionCards[index].querySelector(
                'input[type="radio"]:checked'
            )
        );

    }


    // Update the question navigator.
    function updateNavigator() {

        navigatorButtons.forEach(function (button, index) {

            button.classList.toggle(
                "active",
                index === currentIndex
            );

            button.classList.toggle(
                "answered",
                isAnswered(index)
            );

            button.classList.toggle(
                "unanswered",
                !isAnswered(index)
            );

        });

    }


    // Update progress information.
    function updateProgress() {

        const answeredCount = questionCards.filter(function (card) {

            return card.querySelector(
                'input[type="radio"]:checked'
            );

        }).length;

        const percentage = Math.round(
            (answeredCount / totalQuestions) * 100
        );

        if (progressPercent) {
            progressPercent.textContent = percentage + "%";
        }

        if (progressFill) {
            progressFill.style.width = percentage + "%";
        }

        if (currentQuestionText) {
            currentQuestionText.textContent = currentIndex + 1;
        }

    }


    // Display a selected question.
    function showQuestion(index) {

        if (index < 0 || index >= totalQuestions) {
            return;
        }

        currentIndex = index;

        questionCards.forEach(function (card, cardIndex) {

            card.hidden = cardIndex !== currentIndex;

        });


        if (prevButton) {

            prevButton.disabled = currentIndex === 0;

        }


        if (nextButton) {

            nextButton.hidden =
                currentIndex === totalQuestions - 1;

        }


        if (submitButton) {

            submitButton.hidden =
                currentIndex !== totalQuestions - 1;

        }


        updateProgress();
        updateNavigator();

    }


    // Previous question.
    if (prevButton) {

        prevButton.addEventListener("click", function () {

            showQuestion(currentIndex - 1);

        });

    }


    // Next question.
    if (nextButton) {

        nextButton.addEventListener("click", function () {

            showQuestion(currentIndex + 1);

        });

    }


    // Navigate using question numbers.
    navigatorButtons.forEach(function (button, index) {

        button.addEventListener("click", function () {

            showQuestion(index);

        });

    });


    // Update progress when an answer is selected.
    questionCards.forEach(function (card) {

        const radioButtons = card.querySelectorAll(
            'input[type="radio"]'
        );

        radioButtons.forEach(function (radio) {

            radio.addEventListener("change", function () {

                updateProgress();
                updateNavigator();

            });

        });

    });


    // Validate answers before submitting.
    if (quizForm) {

        quizForm.addEventListener("submit", function (event) {

            const unansweredIndex = questionCards.findIndex(
                function (card) {

                    return !card.querySelector(
                        'input[type="radio"]:checked'
                    );

                }
            );

            if (unansweredIndex !== -1) {

                event.preventDefault();

                showQuestion(unansweredIndex);

                alert(
                    "Please answer all questions before submitting your quiz."
                );

            }

        });

    }


    // Initialize the quiz.
    showQuestion(0);

});