document.addEventListener("DOMContentLoaded", () => {
    const login_nav = document.querySelector(".Login_btn");
    const signup_nav = document.querySelector(".Signup_btn");
    const abc = document.querySelector(".links")?.firstElementChild;
    const btns = document.querySelector(".first-buttons");
    const sign = document.querySelector("#mybtn");
    const maps = document.querySelector(".Maps_btn");
    const adv = document.querySelector("#adv_btn")
    const nearby = document.querySelector("#nearby_btn")
    const appoin = document.querySelector("#appoint_btn")

    document.addEventListener("selectstart", (e) => e.preventDefault());

    if (abc) {
        const child1 = abc.children[0];
        const child2 = abc.children[1];
        const child3 = abc.children[2];

        if (child1) child1.addEventListener("click", () => window.location.href = "home.html");
        if (child2) child2.addEventListener("click", () => window.location.href = "Services.html");
        if (child3) child3.addEventListener("click", () => window.location.href = "ContactUs.html");
    } else {
        console.error("Element with class '.links' not found.");
    }

    if (login_nav) login_nav.addEventListener("click", () => window.location.href = "login.html");
    if (signup_nav) signup_nav.addEventListener("click", () => window.location.href = "SignUp.html");
    if (btns) btns.addEventListener("click", () => window.location.href = "login.html");
    if (sign) sign.addEventListener("click", () => window.location.href = "SignUp.html");
    if (maps) maps.addEventListener("click", () => window.location.href = "Maps.html");
    if(nearby) nearby.addEventListener("click", () => window.location.href = "Maps.html");
    if(appoin) appoin.addEventListener("click", () => window.location.href = "SignUp.html");
    if(adv) adv.addEventListener("click", () => window.location.href = "Services.html");
});
