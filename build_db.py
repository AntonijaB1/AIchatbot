#za izradu vektorske baze
#na nacin da ucitava podatke iz faq.json, pretvara pitanje i odgovot u jedan tekstualni dokument, embedding model pretvara taj tekst u numericki vektor, pa se vektori sptemaju u ChromaDB, pa chatbot onda moze pretrazit tu bazu po znacenju
#radi za semantic search
import json
import chromadb
from sentence_transformers import SentenceTransformer

# učitavanje embedding modela
# model pretvara tekst u numeričke vektore (embeddinge)
model = SentenceTransformer("all-MiniLM-L6-v2")


# učitavanje FAQ podataka iz JSON datoteke
with open("data/faq.json", "r", encoding="utf-8") as f:
    data = json.load(f)


# povezivanje na lokalnu ChromaDB bazu
# ako baza ne postoji, automatski će se kreirati
client = chromadb.PersistentClient(path="./chroma_db")


# kreiranje ili dohvaćanje kolekcije
# kolekcija je kao tablica u bazi
collection = client.get_or_create_collection(
    name="fesb_faq"
)


# liste u koje spremamo podatke prije ubacivanja u bazu
documents = []
metadatas = []
ids = []


# prolazak kroz svaki FAQ objekt iz JSON-a
for i, item in enumerate(data):

    # tekst koji embedding model vidi
    # spajamo pitanje i odgovor u jedan dokument
    text = f"""
    Pitanje: {item['pitanje']}
    Odgovor: {item['odgovor']}
    """

    # spremanje dokumenta u listu
    documents.append(text)

    # spremanje metadata podataka
    # npr. studij, sekcija, tip pitanja...
    metadatas.append(item["metadata"])

    # svaki dokument mora imati jedinstveni ID
    ids.append(str(i))


# generiranje embeddinga za sve dokumente
# embedding = matematički prikaz značenja teksta
embeddings = model.encode(documents).tolist()


# spremanje podataka u ChromaDB
collection.add(

    # originalni tekstovi
    documents=documents,

    # embedding vektori
    embeddings=embeddings,

    # dodatni podaci
    metadatas=metadatas,

    # jedinstveni ID-evi
    ids=ids
)


# završna poruka ako je sve uspješno
print("Vektorska baza kreirana!")