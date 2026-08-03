# app.py
import streamlit as st
from src.chatbot import preparer_faq, answer


st.set_page_config(page_title="Mental Health FAQ Bot", page_icon="💬")
st.title("💬 Mental Health FAQ Chatbot")



# @st.cache_resource : exécute preparer_faq() UNE SEULE FOIS,
# même si Streamlit relance le script à chaque interaction
@st.cache_resource
def charger_faq():
    return preparer_faq()

vec, matrice_vectorisee, faq_reponses = charger_faq()

# Historique de conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage des messages précédents
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Zone de saisie utilisateur
if question := st.chat_input("Posez votre question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    reponse = answer(question, vec, matrice_vectorisee, faq_reponses)

    st.session_state.messages.append({"role": "assistant", "content": reponse})
    with st.chat_message("assistant"):
        st.write(reponse)