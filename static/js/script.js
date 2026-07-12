function copyText(id, button) {

    const element = document.getElementById(id);

    const text = element.dataset.copy || element.textContent.trim();

    navigator.clipboard.writeText(text).then(() => {

        const original = button.innerHTML;

        button.innerHTML = '<i class="bi bi-check-lg"></i>';

        setTimeout(() => {

            button.innerHTML = original;

        }, 1000);

    }).catch(err => {

        console.error("Copy failed:", err);

    });

}