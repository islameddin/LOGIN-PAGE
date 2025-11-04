const display = document.getElementById("display");
const clickSound = new Audio("vat.flac");

function playSound() {
    clickSound.currentTime = 0; // reset sound if button pressed quickly
    clickSound.play();
}

function appendTodisplay(input) {
    playSound();
    display.value += input;
}

function clearDisplay() {
    playSound();
    display.value = "";
}

function backspace() {
    playSound();
    display.value = display.value.slice(0, -1);
}

function calculate() {
    playSound();
    try {
        display.value = eval(display.value);
    } catch {
        display.value = "Error";
    }
}
