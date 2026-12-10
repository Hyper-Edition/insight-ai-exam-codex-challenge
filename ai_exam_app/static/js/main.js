document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.form-group label').forEach((label) => {
        const input = label.previousElementSibling;
        if (!input || !('value' in input)) return;

        const updateState = () => input.classList.toggle('not-empty', Boolean(input.value.trim()));
        updateState();
        input.addEventListener('input', updateState);
    });

    document.querySelectorAll('form[data-confirm]').forEach((form) => {
        form.addEventListener('submit', (event) => {
            if (!window.confirm(form.dataset.confirm || 'Continue with this action?')) {
                event.preventDefault();
            }
        });
    });
});
