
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

/* LOGIN AND SIGNUP PAGE */

.auth-body {
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 25px;
    background:
        radial-gradient(circle at top, #39352d, transparent 45%),
        #101010;
}

.auth-container {
    width: 100%;
    max-width: 430px;
    padding: 40px 30px;
    background: #1b1b1b;
    border: 1px solid #71654e;
    border-radius: 12px;
    text-align: center;
}

.auth-container h1 {
    margin-top: 30px;
    font-size: 30px;
}

.auth-subtitle {
    color: #aaa;
    margin: 10px 0 25px;
}

.auth-container form {
    text-align: left;
}

.auth-container label {
    display: block;
    margin: 15px 0 7px;
    color: #ddd;
}

.auth-container input {
    width: 100%;
    padding: 13px;
    background: #292929;
    color: white;
    border: 1px solid #555;
    border-radius: 5px;
    outline: none;
}

.auth-container input:focus {
    border-color: #c5aa78;
}

.auth-button {
    width: 100%;
    margin-top: 25px;
    padding: 14px;
    background: #c5aa78;
    color: #111;
    border: none;
    border-radius: 5px;
    font-weight: bold;
    cursor: pointer;
}

.auth-button:hover {
    background: #e0c99e;
}

.auth-switch {
    margin-top: 22px;
    color: #bbb;
}

.auth-switch a,
.back-home {
    color: #c5aa78;
    text-decoration: none;
}

.back-home {
    display: inline-block;
    margin-top: 25px;
}

.flash-message {
    background: #3a2929;
    color: #ffcccc;
    padding: 10px;
    border-radius: 5px;
    margin: 15px 0;
}
