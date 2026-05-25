const form = document.querySelector(".input-form");
const input = document.querySelector(".message-input");
const messages = document.querySelector(".chat-messages");

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const pitanje = input.value;

    if (!pitanje.trim()) return;

    // user poruka
    addMessage(pitanje, "user");

    input.value = "";

    // loading poruka
    const loadingDiv = addMessage("Razmišljam...", "bot");

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/chat",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    pitanje: pitanje
                })
            }
        );

        const data = await response.json();

        loadingDiv.querySelector(
            ".message-content"
        ).innerHTML = data.odgovor;

    } catch (error) {

        loadingDiv.querySelector(
            ".message-content"
        ).innerHTML =
            "Greška pri spajanju na server.";
    }
});

function addMessage(text, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", sender);

    messageDiv.innerHTML = `
        <div class="message-content">
            ${text}
        </div>
    `;

    messages.appendChild(messageDiv);

    messages.scrollTop = messages.scrollHeight;

    return messageDiv;
}