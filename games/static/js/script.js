function check(element) {
    if (element.style.backgroundColor != "green") {
        element.style.backgroundColor = "green";
    }
    else {
        element.style.backgroundColor = "var(--bs-card-title-color)";
    }
}