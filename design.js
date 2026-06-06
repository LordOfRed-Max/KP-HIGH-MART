document.addEventListener("DOMContentLoaded", () => {
    console.log("KP HiMart Neural Interface: Connected successfully.");

    // Select all category cards
    const cards = document.querySelectorAll(".cyber-box");

    cards.forEach(card => {
        card.addEventListener("click", () => {
            const category = card.getAttribute("data-category");
            
            // Console response mimicking a 2080 interface
            console.log(`[SYSTEM INFO]: Requesting terminal access to stream: ${category.toUpperCase()}`);
            
            // Temporary Alert for Sci-Fi Effect
            alert(`[AUTHENTICATING] Connecting to KP HiMart ${category.toUpperCase()} Database...`);
        });
    });
});