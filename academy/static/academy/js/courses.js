
document.addEventListener("DOMContentLoaded", () => {

    const searchInput = document.getElementById("courseSearch");
    const searchButton = document.getElementById("searchButton");
    const cards = document.querySelectorAll(".course-card");
    const filters = document.querySelectorAll(".filter-btn");
    const emptyMessage = document.getElementById("searchEmpty");

    let activeFilter = "all";

    function filterCourses() {

        const query = searchInput
            ? searchInput.value.trim().toLowerCase()
            : "";

        let visibleCount = 0;

        cards.forEach(card => {

            const title = card.dataset.title || "";
            const category = card.dataset.category || "";
            const description = card.dataset.description || "";

            const matchesSearch =
                title.includes(query) ||
                category.includes(query) ||
                description.includes(query);

            const matchesFilter =
                activeFilter === "all" ||
                category.includes(activeFilter);

            const visible = matchesSearch && matchesFilter;

            card.hidden = !visible;

            if (visible) visibleCount++;
        });

        if (emptyMessage) {
            emptyMessage.hidden = visibleCount !== 0;
        }
    }

    if (searchInput) {
        searchInput.addEventListener("input", filterCourses);
    }

    if (searchButton) {
        searchButton.addEventListener("click", filterCourses);
    }

    if (searchInput) {
        searchInput.addEventListener("keydown", event => {
            if (event.key === "Enter") {
                filterCourses();
            }
        });
    }

    filters.forEach(button => {
        button.addEventListener("click", () => {

            filters.forEach(item => item.classList.remove("active"));

            button.classList.add("active");
            activeFilter = button.dataset.filter;

            filterCourses();
        });
    });

});
