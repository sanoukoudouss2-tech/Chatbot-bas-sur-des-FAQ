## TF-IDF veut dire Term Frequency – Inverse Document Frequency. Il attribue à chaque mot un score selon deux critères :
## TF (term frequency) designe combien de fois un nom apparait dans l'ensemble du document
## IDF (inverse document frequency) indique combien de fois ce mot est rare ou recurent parmis tous les documents. Dans notre cas un document represente une faq


from sklearn.feature_extraction.text import TfidfVectorizer
def vectorizer(tokens):
    vectorizer = TfidfVectorizer()
    faq_vectors = vectorizer.fit_transform(tokens)## vectoriser retourne une matrice où chaque ligne est une question faq
                                                    ## Et chaque colonne est un mot de l'ensemble des documents

    return faq_vectors,vectorizer
