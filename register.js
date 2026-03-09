// Register page specific JavaScript

document.addEventListener('DOMContentLoaded', function () {
    const usernameInput = document.getElementById('username');
    const emailInput = document.getElementById('email');
    const usernameCheck = document.getElementById('username-check');
    const emailCheck = document.getElementById('email-check');

    // Username availability check
    if (usernameInput && usernameCheck) {
        let usernameTimeout;
        usernameInput.addEventListener('input', function () {
            clearTimeout(usernameTimeout);
            const username = this.value.trim();

            if (username.length >= 3) {
                usernameCheck.textContent = '⏳ Checking...';
                usernameCheck.style.color = '#f39c12';

                usernameTimeout = setTimeout(() => {
                    fetch(`/api/users/check-username/${username}`)
                        .then(response => response.json())
                        .then(data => {
                            if (data.available) {
                                usernameCheck.textContent = '✓ Username available';
                                usernameCheck.style.color = '#27ae60';
                                usernameInput.style.borderColor = '#27ae60';
                            } else {
                                usernameCheck.textContent = '✗ Username already taken';
                                usernameCheck.style.color = '#e74c3c';
                                usernameInput.style.borderColor = '#e74c3c';
                            }
                        })
                        .catch(error => {
                            console.error('Error checking username:', error);
                        });
                }, 500);
            } else if (username.length > 0) {
                usernameCheck.textContent = '❌ Username too short (min 3 characters)';
                usernameCheck.style.color = '#e74c3c';
                usernameInput.style.borderColor = '#e74c3c';
            } else {
                usernameCheck.textContent = '';
                usernameInput.style.borderColor = '#bdc3c7';
            }
        });
    }

    // Email availability check
    if (emailInput && emailCheck) {
        let emailTimeout;
        emailInput.addEventListener('input', function () {
            clearTimeout(emailTimeout);
            const email = this.value.trim();

            // Simple email validation
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

            if (emailRegex.test(email)) {
                emailCheck.textContent = '⏳ Checking...';
                emailCheck.style.color = '#f39c12';

                emailTimeout = setTimeout(() => {
                    fetch(`/api/users/check-email/${email}`)
                        .then(response => response.json())
                        .then(data => {
                            if (data.available) {
                                emailCheck.textContent = '✓ Email available';
                                emailCheck.style.color = '#27ae60';
                                emailInput.style.borderColor = '#27ae60';
                            } else {
                                emailCheck.textContent = '✗ Email already registered';
                                emailCheck.style.color = '#e74c3c';
                                emailInput.style.borderColor = '#e74c3c';
                            }
                        })
                        .catch(error => {
                            console.error('Error checking email:', error);
                        });
                }, 500);
            } else if (email.length > 0) {
                emailCheck.textContent = '❌ Invalid email format';
                emailCheck.style.color = '#e74c3c';
                emailInput.style.borderColor = '#e74c3c';
            } else {
                emailCheck.textContent = '';
                emailInput.style.borderColor = '#bdc3c7';
            }
        });
    }
});
