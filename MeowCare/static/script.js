function performSimpleCheck() {
    const inputField = document.getElementById('targetName').value;
    if (inputField.trim().length < 2) {
        alert("🐾 Oh no! Pet names must be at least 2 characters long!");
        return false;
    }
    return true;
}