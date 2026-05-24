// -------------------------------
// Simple Frontend Authentication
// -------------------------------

function login() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    if (!email || !password) {
        alert("Please enter email and password");
        return;
    }

    // Save login state
    localStorage.setItem("loggedIn", "true");
    localStorage.setItem("userEmail", email);

    // Redirect to dashboard
    window.location.href = "/dashboard";
}

function signup() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    if (!email || !password) {
        alert("Please fill all fields");
        return;
    }

    alert("Signup successful! Please login.");
    window.location.href = "/";
}

function logout() {
    localStorage.removeItem("loggedIn");
    localStorage.removeItem("userEmail");
    window.location.href = "/";
}
