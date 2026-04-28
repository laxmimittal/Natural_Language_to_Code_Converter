document.addEventListener("DOMContentLoaded", () => {

    const content = document.getElementById("page-content");

    // Entry animation
    setTimeout(() => {
        content.classList.remove("fade-enter");
        content.classList.add("fade-enter-active");
    }, 50);

    // Handle navigation clicks
    document.querySelectorAll(".nav-btn").forEach(btn => {
        btn.addEventListener("click", function(e) {

            e.preventDefault();
            const link = this.href;

            content.classList.remove("fade-enter-active");
            content.classList.add("fade-exit-active");

            setTimeout(() => {
                window.location.href = link;
            }, 300);
        });
    });

});