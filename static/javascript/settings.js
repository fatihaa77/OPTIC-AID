function openUniqueModal() {
    document.getElementById('unique_modal_overlay').style.display = 'flex';
}

function closeUniqueModal() {
    document.getElementById('unique_modal_overlay').style.display = 'none';
}

function showUniqueSection(section) {
    document.querySelectorAll('.unique_modal_content').forEach(div => div.classList.remove('active'));
    document.getElementById(section).classList.add('active');
}

function uniqueLogout() {
    alert("Logging out...");
    closeUniqueModal();
}

document.getElementById('unique_modal_overlay').addEventListener('click', function(event) {
    if (event.target === this) {
        closeUniqueModal();
    }
});
