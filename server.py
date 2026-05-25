#ovo backend
#primi pitanje, pretvori u embedding, pretrazi bazu, nadje najslicniji odgovor i vrati ga frontendu

# uvoz FastAPI biblioteka

from fastapi import FastAPI
# FastAPI služi za izradu backend servera

from fastapi.middleware.cors import CORSMiddleware
# omogućava komunikaciju između frontenda i backenda

from pydantic import BaseModel
# koristi se za definiranje strukture JSON podataka



# uvoz biblioteka za AI dio

import chromadb
# ChromaDB je vektorska baza

from sentence_transformers import SentenceTransformer
# embedding model za pretvaranje teksta u vektore



# kreiranje FastAPI aplikacije
app = FastAPI()



# postavljanje CORS pravila
# omogućava da frontend može slati requestove serveru

app.add_middleware(

    CORSMiddleware,

    # dozvoli pristup svim domenama
    allow_origins=["*"],

    # dozvoli credentials
    allow_credentials=True,

    # dozvoli sve HTTP metode
    allow_methods=["*"],

    # dozvoli sva zaglavlja
    allow_headers=["*"],
)



# učitavanje embedding modela

model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# ovaj model pretvara tekst u embeddinge
# multilingual model bolje radi za hrvatski jezik



# povezivanje na lokalnu ChromaDB bazu

client = chromadb.PersistentClient(
    path="./chroma_db"
)

# otvara postojeću bazu spremljenu u chroma_db folderu



# dohvaćanje kolekcije iz baze

collection = client.get_collection(
    "fesb_faq"
)

# kolekcija sadrži FAQ dokumente i embeddinge



# definiranje strukture requesta

class Question(BaseModel):

    # korisnik šalje pitanje kao string
    pitanje: str



# API endpoint

@app.post("/chat")

# ova funkcija se pokreće kad frontend pošalje POST request na /chat

def chat(question: Question):



    # pretvaranje korisničkog pitanja u embedding

    query_embedding = model.encode(
        question.pitanje
    ).tolist()

    # primjer:
    #
    # "Kako upisati drugu godinu?"
    #
    # ↓
    #
    # [0.182, -0.551, 0.774, ...]



    # pretraga vektorske baze

    results = collection.query(

        # embedding korisničkog pitanja
        query_embeddings=[query_embedding],

        # vrati najbolji rezultat
        n_results=1
    )



    # dohvaćanje pronađenog dokumenta

    full_text = results["documents"][0][0]

    # rezultat izgleda otprilike ovako:
    #
    # Pitanje: ...
    # Odgovor: ...



    # izdvajanje samo odgovora

    odgovor = full_text.split(
        "Odgovor:"
    )[-1].strip()

    # split odvaja tekst nakon "Odgovor:"
    # strip uklanja praznine i enter znakove



    # slanje odgovora frontend aplikaciji

    return {

        # JSON odgovor koji frontend prima
        "odgovor": odgovor
    }