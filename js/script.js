console.log("Student Management System JS Loaded");


// =====================================
// ADD STUDENT VALIDATION
// =====================================

function validateStudent() {

    const name = document.getElementById("name").value.trim();
    const roll = document.getElementById("roll").value.trim();
    const course = document.getElementById("course").value.trim();

    if (!name || !roll || !course) {
        alert("Please fill all student details!");
        return false;
    }

    return true;
}


// =====================================
// SEARCH STUDENT
// =====================================

function searchStudent() {

    const searchInput = document.getElementById("search");

    if (!searchInput) return;

    const name = searchInput.value.trim();

    if (!name) {
        alert("Please enter student name!");
        return;
    }

    window.location.href = "/search?name=" + encodeURIComponent(name);
}


// =====================================
// SHOW ALL STUDENTS
// =====================================

function showAllStudents() {
    window.location.href = "/";
}


// =====================================
// DOM LOADED
// =====================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("DOM Loaded Successfully");

});