
document.addEventListener("DOMContentLoaded", function () {

    const monthLabel = document.getElementById("sd-calendar-month");
    const daysContainer = document.getElementById("sd-calendar-days");
    const previousButton = document.getElementById("sd-calendar-prev");
    const nextButton = document.getElementById("sd-calendar-next");
    const todayButton = document.getElementById("sd-calendar-today");

    if (
        !monthLabel ||
        !daysContainer ||
        !previousButton ||
        !nextButton ||
        !todayButton
    ) {
        return;
    }

    const today = new Date();

    let currentMonth = today.getMonth();
    let currentYear = today.getFullYear();

    let selectedDate = new Date(
        today.getFullYear(),
        today.getMonth(),
        today.getDate()
    );

    function renderCalendar() {

        daysContainer.innerHTML = "";

        const firstDay = new Date(
            currentYear,
            currentMonth,
            1
        ).getDay();

        const daysInMonth = new Date(
            currentYear,
            currentMonth + 1,
            0
        ).getDate();

        monthLabel.textContent = new Date(
            currentYear,
            currentMonth,
            1
        ).toLocaleDateString("en-US", {
            month: "long",
            year: "numeric"
        });

        // Empty spaces before the first date
        for (let i = 0; i < firstDay; i++) {

            const emptyDay = document.createElement("span");

            emptyDay.className =
                "sd-calendar-day sd-calendar-empty";

            daysContainer.appendChild(emptyDay);
        }

        // Create calendar dates
        for (let day = 1; day <= daysInMonth; day++) {

            const dateButton = document.createElement("button");

            dateButton.type = "button";
            dateButton.className = "sd-calendar-day";
            dateButton.textContent = day;

            dateButton.setAttribute(
                "aria-label",
                `Select ${day}`
            );

            const isToday =
                day === today.getDate() &&
                currentMonth === today.getMonth() &&
                currentYear === today.getFullYear();

            const isSelected =
                day === selectedDate.getDate() &&
                currentMonth === selectedDate.getMonth() &&
                currentYear === selectedDate.getFullYear();

            if (isToday) {
                dateButton.classList.add("sd-calendar-today");
            } else if (isSelected) {
                dateButton.classList.add("sd-calendar-selected");
            }

            dateButton.addEventListener("click", function () {

                selectedDate = new Date(
                    currentYear,
                    currentMonth,
                    day
                );

                renderCalendar();

            });

            daysContainer.appendChild(dateButton);
        }

    }


    // Previous month
    previousButton.addEventListener("click", function () {

        currentMonth--;

        if (currentMonth < 0) {
            currentMonth = 11;
            currentYear--;
        }

        renderCalendar();

    });


    // Next month
    nextButton.addEventListener("click", function () {

        currentMonth++;

        if (currentMonth > 11) {
            currentMonth = 0;
            currentYear++;
        }

        renderCalendar();

    });


    // Return to current month
    todayButton.addEventListener("click", function () {

        currentMonth = today.getMonth();
        currentYear = today.getFullYear();

        selectedDate = new Date(
            today.getFullYear(),
            today.getMonth(),
            today.getDate()
        );

        renderCalendar();

    });


    renderCalendar();

});
