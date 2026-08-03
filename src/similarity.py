from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from src.preprocessing import preprocess
from src.embedding import vectorizer_ebdg

def proximite(user_question,vectorizer, faq_vectors, faq_answers, threshold=0.3):
    # 1. Prétraiter et vectoriser la question utilisateur
    user_clean = preprocess(user_question)
    user_vector = vectorizer.transform([user_clean])

    # 2. Calculer la similarité avec toutes les questions FAQ
    ## ca retourne un tableau (1,nbre de faq) des scores de similarités calculé
    similarities = cosine_similarity(user_vector, faq_vectors)

    # 3. Trouver l'index du meilleur score pour pouvoir l'associer au tableau deja existant et ainsi recuperer la reponse
    best_idx = np.argmax(similarities)
    best_score = similarities[0, best_idx]

    # 4. Vérifier le seuil
    if best_score < threshold:
        return "Sorry, I don't understand your question. Could you rephrase it?", best_score

    return faq_answers[best_idx], best_score

def proximite_ebdg(user_question,faq_vector,faq_answer,threshold=0.3):
    user_question = vectorizer_ebdg(user_question)
    user_question = user_question.reshape(1,-1)
    similarities = cosine_similarity(user_question, faq_vector)
    best_idx = np.argmax(similarities)
    best_score = similarities[0,best_idx]
    if best_score < threshold:
        return "Sorry, I don't understand your question. Could you rephrase it?", best_score
    return faq_answer[best_idx], best_score
    
