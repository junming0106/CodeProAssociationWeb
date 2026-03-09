document.addEventListener('DOMContentLoaded', function () {
    const signupSection = document.getElementById('signup-form');
    const groupSelect = document.getElementById('id_preferred_group');
    const form = document.querySelector('.lion-form');

    function smoothToSignup() {
        if (signupSection) {
            signupSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    }

    document.querySelectorAll('.js-scroll-to-signup').forEach(function (el) {
        el.addEventListener('click', function (event) {
            event.preventDefault();
            smoothToSignup();
        });
    });

    document.querySelectorAll('.js-group-btn').forEach(function (el) {
        el.addEventListener('click', function (event) {
            event.preventDefault();
            const group = el.getAttribute('data-group');
            if (groupSelect && group) {
                groupSelect.value = group;
            }
            smoothToSignup();
        });
    });

    if (!form) {
        return;
    }

    form.addEventListener('submit', function (event) {
        const requiredIds = [
            'id_parent_name',
            'id_parent_phone',
            'id_parent_email',
            'id_student_name',
            'id_student_grade',
            'id_preferred_group',
        ];
        const missing = requiredIds.some(function (id) {
            const field = document.getElementById(id);
            return !field || !field.value.trim();
        });
        if (missing) {
            event.preventDefault();
            alert('請先完成所有必填欄位。');
            smoothToSignup();
        }
    });
});
