import requests
from bs4 import BeautifulSoup
import time
from pymongo import MongoClient

def fetch_article_links(base_url, max_articles=15):
    """
    Συλλέγει τα URLs των άρθρων από την αρχική σελίδα ροής ειδήσεων.
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    response = requests.get(base_url, headers=headers)
    soup = BeautifulSoup(response.content, 'lxml')
    
    article_links = []
    
    # Χρησιμοποιούμε το tag που βρήκαμε με το Inspect
    for link in soup.select('h2.bold a', href=True):
        url = link['href']
        if not url.startswith('http'):
            url = 'https://www.capital.gr' + url
            
        if url not in article_links:
            article_links.append(url)
            
        if len(article_links) >= max_articles:
            break
            
    return article_links

def scrape_article_data(url):
    """
    Αντλεί τον τίτλο, την ημερομηνία και το καθαρό κείμενο από ένα άρθρο.
    """
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'lxml')
    
    title_tag = soup.find('h1')
    title = title_tag.text.strip() if title_tag else "No Title"
    
    date_tag = soup.find('span', class_='article-date')
    date = date_tag.text.strip() if date_tag else "Unknown Date"
    
    content_div = soup.find('div', class_='article-body')
    
    content_div = soup.find('div', class_='article-body')
    
    # Τραβάμε ΟΛΕΣ τις παραγράφους της σελίδας
    paragraphs = soup.find_all('p')
    
    # Κρατάμε μόνο τις παραγράφους που έχουν νόημα (πάνω από 30 χαρακτήρες)
    # για να αποφύγουμε μικρά κείμενα από footer ή μενού
    valid_paragraphs = [p.text.strip() for p in paragraphs if len(p.text.strip()) > 30]
    full_text = " ".join(valid_paragraphs)
    
    return {
        "title": title,
        "url": url,
        "date": date,
        "content": full_text
    }

def main():
    target_feed_url = 'https://www.capital.gr/oikonomia'
    print(f"Ξεκινάει η συλλογή URLs από: {target_feed_url}")
    
    links = fetch_article_links(target_feed_url, max_articles=15)
    print(f"Βρέθηκαν {len(links)} άρθρα. Ξεκινάει η ανάλυση περιεχομένου...\n")
    
    scraped_data = []
    for i, link in enumerate(links):
        print(f"Scraping [{i+1}/15]: {link}")
        data = scrape_article_data(link)
        scraped_data.append(data)
        time.sleep(1)
        
    print("\nΤο Web Crawling ολοκληρώθηκε! Ξεκινάει η σύνδεση με MongoDB...")
    
    # ---------------------------------------------------------
    # ΒΗΜΑ 1.2: Αποθήκευση & Σύνθετη Αναζήτηση στη MongoDB
    # ---------------------------------------------------------
    
    # 1. Σύνδεση με τη βάση
    client = MongoClient('localhost', 27017)
    db = client['web_data']
    collection = db['articles']
    
    # Καθαρισμός παλιών εγγραφών για να έχουμε καθαρό δείγμα κάθε φορά
    collection.delete_many({})
    
    # 2. Αποθήκευση εγγράφων
    if scraped_data:
        collection.insert_many(scraped_data)
        print(f"Αποθηκεύτηκαν επιτυχώς {len(scraped_data)} άρθρα στη MongoDB!")
        
        # 3. Δημιουργία Text Index στα πεδία content και title
        collection.create_index([("content", "text"), ("title", "text")])
        print("Δημιουργήθηκε Text Index στα πεδία 'content' και 'title'.")
        
        # 4. Σύνθετο Ερώτημα (Complex Query)
        # Ψάχνουμε άρθρα που περιέχουν τη λέξη "ευρώ" ΣΤΟ ΚΕΙΜΕΝΟ και έχουν ΗΜΕΡΟΜΗΝΙΑ
        search_query = {
            "$text": {"$search": "ευρώ"},
            "date": {"$ne": "Unknown Date"}  # Φιλτράρισμα με βάση το μεταδεδομένο
        }
        
        results = list(collection.find(search_query))
        print(f"\nΑποτελέσματα Σύνθετης Αναζήτησης (Λέξη: 'ευρώ' με γνωστή ημερομηνία):")
        print(f"Βρέθηκαν {len(results)} σχετικά άρθρα.")
        for res in results:
            print(f"- {res['title']}")

if __name__ == "__main__":
    main()