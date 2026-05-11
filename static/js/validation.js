// validation.js - Form validation for Elite Cricket Academy

function showError(input, message) {
    let error = input.parentElement.querySelector('.error-message');
    if (!error) {
        error = document.createElement('div');
        error.className = 'error-message';
        error.style.color = '#ef4444';
        error.style.fontSize = '13px';
        error.style.marginTop = '4px';
        error.style.fontWeight = '500';
        input.parentElement.appendChild(error);
    }
    error.textContent = message;
    input.classList.add('input-error');
}

function clearError(input) {
    let error = input.parentElement.querySelector('.error-message');
    if (error) error.remove();
    input.classList.remove('input-error');
}

function validateAge(input) {
    const value = input.value.trim();
    if (!/^[0-9]+$/.test(value) || value < 4 || value > 60) {
        showError(input, 'Age must be a number between 4 and 60');
        return false;
    }
    clearError(input);
    return true;
}

function validateNumeric(input) {
    const value = input.value.trim();
    if (value && !/^[0-9]+$/.test(value)) {
        showError(input, 'Only numbers are allowed');
        return false;
    }
    clearError(input);
    return true;
}

function filterNumericInput(input) {
    input.value = input.value.replace(/[^0-9]/g, '');
}

function validateText(input) {
    const value = input.value.trim();
    if (value && !/^[A-Za-z ]+$/.test(value)) {
        showError(input, 'Only letters are allowed');
        return false;
    }
    clearError(input);
    return true;
}

function filterTextInput(input) {
    input.value = input.value.replace(/[^A-Za-z ]/g, '');
}

function validateUsername(input) {
    const value = input.value.trim();
    if (!/^[A-Za-z0-9]+$/.test(value)) {
        showError(input, 'Username can only contain letters and numbers, no spaces');
        return false;
    }
    clearError(input);
    return true;
}

function validateEmail(input) {
    const value = input.value.trim();
    const emailPattern = /^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;
    if (!emailPattern.test(value)) {
        showError(input, 'Please enter a valid email address');
        return false;
    }
    clearError(input);
    return true;
}

function attachValidation(form, config) {
    form.addEventListener('submit', function(e) {
        let valid = true;
        for (const field of config) {
            const input = form.querySelector(`[name="${field.name}"]`);
            if (!input) continue;
            let result = true;
            switch (field.type) {
                case 'age': result = validateAge(input); break;
                case 'numeric': result = validateNumeric(input); break;
                case 'text': result = validateText(input); break;
                case 'username': result = validateUsername(input); break;
                case 'email': result = validateEmail(input); break;
            }
            if (!result) valid = false;
        }
        if (!valid) e.preventDefault();
    });
    // Real-time validation and filtering
    for (const field of config) {
        const input = form.querySelector(`[name="${field.name}"]`);
        if (!input) continue;
        input.addEventListener('input', function() {
            // Apply filtering based on field type
            switch (field.type) {
                case 'numeric': filterNumericInput(input); break;
                case 'text': filterTextInput(input); break;
            }
            // Then validate
            switch (field.type) {
                case 'age': validateAge(input); break;
                case 'numeric': validateNumeric(input); break;
                case 'text': validateText(input); break;
                case 'username': validateUsername(input); break;
                case 'email': validateEmail(input); break;
            }
        });
    }
}
