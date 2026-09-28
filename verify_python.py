from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = [
    "Οι κύριοι στόχοι είναι να εισαγάγει τον αναγνώστη στις έννοιες των συστημάτων διοίκησης",
    "Η διαχείριση και διαχείριση πόρων γράφτηκε από τον thea",
    "Το επιχειρησιακό βιβλίο αναφέρεται σε θέματα επιχειρησιακής διοικητικής ευφυΐας",
    "Η επισήμανση των λαθών του balanou και η ευφυής διαχείρισή τους έγινε από τον thea"
]

query = ["επιχειρησιακή διαχείριση ευφυΐας balanou"]

# Δημιουργία TF-IDF και υπολογισμός Cosine Similarity
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(docs)
query_vec = vectorizer.transform(query)

scores = cosine_similarity(query_vec, tfidf_matrix).flatten()

print("--- Αποτελέσματα Κατάταξης Python (Scikit-Learn) ---")
for i in scores.argsort()[::-1]:
    print(f"Έγγραφο {i+1} | Σκορ: {scores[i]:.4f}")
