
// KrishiJal Website JavaScript

console.log("Welcome to KrishiJal!");

// Website welcome message
window.addEventListener("load", function () {
    console.log("KrishiJal website loaded successfully.");
});

// Navigation message
document.querySelectorAll("nav a").forEach(function (link) {
    link.addEventListener("click", function () {
        console.log("Navigation:", link.textContent);
    });
});

// Current year in footer
const footer = document.querySelector("footer");

if (footer) {
    footer.innerHTML =
        "<p>© " + new Date().getFullYear() +
        " KrishiJal | Smart Irrigation System</p>";
}
