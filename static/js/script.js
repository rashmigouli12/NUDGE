
// =================================
// NUDGE - JAVASCRIPT
// =================================


// 1. MOBILE NAVIGATION MENU

const menuBtn = document.getElementById("menuBtn");
const navLinks = document.getElementById("navLinks");

if (menuBtn && navLinks) {

    menuBtn.addEventListener("click", function () {

        navLinks.classList.toggle("active");

    });

}


// 2. SMART DEALS SEARCH

const dealSearch = document.getElementById("dealSearch");

const dealCards = document.querySelectorAll(".deal-card");

if (dealSearch) {

    dealSearch.addEventListener("input", function () {

        const searchValue = dealSearch.value.toLowerCase();

        dealCards.forEach(function (card) {

            const cardText = card.innerText.toLowerCase();

            if (cardText.includes(searchValue)) {

                card.style.display = "block";

            } else {

                card.style.display = "none";

            }

        });

    });

}


// 3. NAVIGATION MENU CLOSE AFTER CLICK

if (navLinks) {

    const navItems = navLinks.querySelectorAll("a");

    navItems.forEach(function (item) {

        item.addEventListener("click", function () {

            navLinks.classList.remove("active");

        });

    });

}


console.log("NUDGE website JavaScript loaded successfully!");



