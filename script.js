//povezuje fronted s backendom
//uzima pitanje iz polja, salje ga backendu, prima odgovor i prikaze odgovor u chat prozoru
// dohvaćanje HTML elemenata iz index.html

const form = document.querySelector(".input-form");
// dohvaća formu za slanje poruke

const input = document.querySelector(".message-input");
// dohvaća input polje u koje korisnik upisuje pitanje

const messages = document.querySelector(".chat-messages");
// dohvaća dio stranice gdje se prikazuju sve poruke



// osluškivanje submit događaja forme
// pokreće se kad korisnik klikne send ili pritisne Enter

form.addEventListener("submit", async (e) => {

    // sprječava refresh stranice
    e.preventDefault();



    // uzima tekst iz input polja
    const pitanje = input.value;



    // provjera je li input prazan
    // trim() uklanja praznine
    if (!pitanje.trim()) return;



    // prikaz korisničke poruke u chatu
    addMessage(pitanje, "user");



    // briše tekst iz input polja nakon slanja
    input.value = "";



    // privremena loading poruka
    // prikazuje se dok server obrađuje pitanje
    const loadingDiv = addMessage("Razmišljam...", "bot");



    // pokušaj slanja pitanja backend serveru
    try {

        // slanje HTTP requesta prema FastAPI serveru
        const response = await fetch(

            // endpoint backend servera
            "http://127.0.0.1:8000/chat",

            {
                // metoda slanja podataka
                method: "POST",

                // govorimo serveru da šaljemo JSON
                headers: {
                    "Content-Type": "application/json"
                },

                // pretvaranje JavaScript objekta u JSON
                body: JSON.stringify({

                    // pitanje koje korisnik šalje
                    pitanje: pitanje
                })
            }
        );



        // pretvaranje server odgovora iz JSON-a u JS objekt
        const data = await response.json();



        // zamjena loading poruke pravim odgovorom
        loadingDiv.querySelector(
            ".message-content"
        ).innerHTML = data.odgovor;



    // ako dođe do greške
    } catch (error) {



        // prikaz error poruke
        loadingDiv.querySelector(
            ".message-content"
        ).innerHTML =
            "Greška pri spajanju na server.";
    }
});





// funkcija za dodavanje nove poruke u chat

function addMessage(text, sender) {



    // stvaranje novog HTML div elementa
    const messageDiv = document.createElement("div");



    // dodavanje CSS classova
    // npr:
    //
    // class="message user"
    // ili
    // class="message bot"
    messageDiv.classList.add("message", sender);



    // dodavanje HTML sadržaja poruke
    messageDiv.innerHTML = `
        <div class="message-content">
            ${text}
        </div>
    `;



    // dodavanje poruke u chat prozor
    messages.appendChild(messageDiv);



    // automatski scroll na zadnju poruku
    messages.scrollTop = messages.scrollHeight;



    // vraća kreirani HTML element
    return messageDiv;
}