import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize


stop_words = set(stopwords.words('english'))## dictionnaire des stopswords
lemmatizer = WordNetLemmatizer() ## lemmatizer est utilisé pour ramener un mot a sa forme de base

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)## Supprime tout ce qui n'est pas une lettre de a à z et le remplace par un espace
    tokens = word_tokenize(text)
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t not in stop_words and len(t) > 1]
    return " ".join(tokens) ## retourne en une seule liste de tokens séparés par un espace

