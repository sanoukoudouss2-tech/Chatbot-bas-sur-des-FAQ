# chatbot.py
from src.data_loader import lire_fichier
from src.preprocessing import preprocess
from src.similarity import proximite,proximite_ebdg
from src.vectorizer import vectorizer
from src.embedding import vectorizer_ebdg

chemin = r"C:/Users/sanou/Documents/Documents_1/CODE_ALPHA/FAQ Chatbot/data/Mental_Health_FAQ.csv"

def preparer_faq():
    """À appeler une seule fois, au démarrage."""
    faq_questions, faq_reponses = lire_fichier(chemin)
    questions_tokenises = [preprocess(q) for q in faq_questions]
    matrice_vectorisee,vec = vectorizer(questions_tokenises)
    return vec, matrice_vectorisee, faq_reponses

def answer(requette, vec, matrice_vectorisee, faq_reponses):
    """Appelée à chaque question."""
    reponse, score = proximite(requette, vec, matrice_vectorisee, faq_reponses)
    return reponse


def preparer_faq_ebdg():
    faq_questions, faq_reponses = lire_fichier(chemin)
    faq_questions = vectorizer_ebdg(faq_questions)
    
    return faq_questions,faq_reponses


def answer_ebdg(user_question,faq_question,faq_answer):

    reponse,score = proximite_ebdg(user_question,faq_question,faq_answer)
    return reponse
