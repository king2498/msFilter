import faiss
import numpy as np
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class VectorStore:
    def __init__(self):
        self.index = faiss.IndexFlatL2(1536)
        self.data = []

    def embed(self, text):
        emb = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return np.array(emb.data[0].embedding, dtype="float32")

    def add(self, text):
        vec = self.embed(text)
        self.index.add(np.array([vec]))
        self.data.append(text)

    def search(self, query, k=2):
        vec = self.embed(query)
        D, I = self.index.search(np.array([vec]), k)
        return [self.data[i] for i in I[0] if i < len(self.data)]