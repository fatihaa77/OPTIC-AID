var swiper = new Swiper(".custom-swiper", {
    slidesPerView: "auto",
    centeredSlides: true,
    loop: false, // No infinite scroll
    pagination: {
        el: ".swiper-pagination",
        clickable: true,
    },
});