from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import chromadb
from sentence_transformers import SentenceTransformer

# FastAPI app
app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# embedding model
model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# ChromaDB
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    "fesb_faq"
)

# request model
class Question(BaseModel):
    pitanje: str


@app.post("/chat")
def chat(question: Question):

    query_embedding = model.encode(
        question.pitanje
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=1
    )

    full_text = results["documents"][0][0]

    odgovor = full_text.split(
        "Odgovor:"
    )[-1].strip()

    return {
        "odgovor": odgovor
    }