// Mejora progresiva: evita doble envío de los formularios.
// La aplicación funciona igual si JavaScript está deshabilitado.
document.querySelectorAll("form").forEach((form) => {
    form.addEventListener("submit", () => {
        const button = form.querySelector("button[type='submit']");
        if (button) {
            button.disabled = true;
            button.textContent = "Cargando...";
        }
    });
});