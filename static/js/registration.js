
    document.querySelector('form').addEventListener('submit', function(e) {
        const password = document.getElementById('password').value;
        const confirmPassword = document.getElementById('confirmpassword').value;
        const errorText = document.getElementById('passworderror');

        if (password !== confirmPassword) {
            e.preventDefault();
            errorText.classList.remove('d-none');
        } else {
            errorText.classList.add('d-none');
        }
    });
