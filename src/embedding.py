from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
def vectorizer_ebdg(phrase):
    vecteur = model.encode(phrase)
    return vecteur