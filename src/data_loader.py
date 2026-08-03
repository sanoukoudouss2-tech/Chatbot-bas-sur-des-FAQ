import pandas as pd

def lire_fichier(chemin):
    df = pd.read_csv(chemin)
    faq_questions = df["Questions"].tolist()
    faq_reponses = df["Answers"].tolist()
    return faq_questions,faq_reponses
