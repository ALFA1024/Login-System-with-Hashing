// Main JavaScript for Login System

// Show alert with fadeout
function showAlert(message, type = 'info') {
    const alert = document.createElement('div');
    alert.className = `alert alert-${type}`;
    alert.textContent = message;

    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alert, container.firstChild);

        setTimeout(() => {
            alert.remove();
        }, 5000);
    }
}

// Form submission handler
document.addEventListener('DOMContentLoaded', function () {
    console.log('Page loaded successfully');

    // Password match checker
    const passwordInput = document.getElementById('password');
    const confirmPasswordInput = document.getElementById('confirm_password');
    const passwordMatchElement = document.getElementById('password-match');

    if (confirmPasswordInput && passwordMatchElement) {
        confirmPasswordInput.addEventListener('input', function () {
            if (this.value !== passwordInput.value) {
                passwordMatchElement.textContent = '❌ Passwords do not match';
                passwordMatchElement.style.color = '#e74c3c';
                this.style.borderColor = '#e74c3c';
            } else if (this.value) {
                passwordMatchElement.textContent = '✓ Passwords match';
                passwordMatchElement.style.color = '#27ae60';
                this.style.borderColor = '#27ae60';
            } else {
                passwordMatchElement.textContent = '';
                this.style.borderColor = '#bdc3c7';
            }
        });
    }
});
