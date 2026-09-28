from pymongo import MongoClient

# Σύνδεση και δημιουργία νέας προσωρινής συλλογής
client = MongoClient('localhost', 27017)
db = client['web_data']
collection = db['toy_documents']
collection.drop() # Καθαρίζουμε τυχόν παλιά δεδομένα

# Τα 4 έγγραφα (με το όνομα thea και το επώνυμο balanou)
docs = [
    {"_id": 1, "text": "Οι κύριοι στόχοι είναι να εισαγάγει τον αναγνώστη στις έννοιες των συστημάτων διοίκησης"},
    {"_id": 2, "text": "Η διαχείριση και διαχείριση πόρων γράφτηκε από τον thea"},
    {"_id": 3, "text": "Το επιχειρησιακό βιβλίο αναφέρεται σε θέματα επιχειρησιακής διοικητικής ευφυΐας"},
    {"_id": 4, "text": "Η επισήμανση των λαθών του balanou και η ευφυής διαχείρισή τους έγινε από τον thea"}
]

collection.insert_many(docs)

# Δημιουργία Text Index με ορισμό γλώσσας "none" 
# (αφού η MongoDB δεν υποστηρίζει εγγενώς τα ελληνικά στους Text Indexes)
collection.create_index([("text", "text")], default_language="none")

query = "επιχειρησιακή διαχείριση ευφυΐας balanou"

# Αναζήτηση και ταξινόμηση βάσει του εσωτερικού textScore της MongoDB
results = collection.find(
    {"$text": {"$search": query}},
    {"score": {"$meta": "textScore"}}
).sort([("score", {"$meta": "textScore"})])

print("--- Αποτελέσματα Κατάταξης MongoDB ---")
for res in results:
    print(f"Έγγραφο {res['_id']} | Σκορ: {res['score']:.4f}")
