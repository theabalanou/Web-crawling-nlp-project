# 📈 End-to-End News Scraper & NLP Search Engine

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![MongoDB](https://img.shields.io/badge/MongoDB-NoSQL-green.svg)
![NLP](https://img.shields.io/badge/NLP-NLTK%20%7C%20Scikit--Learn-orange.svg)

## 📌 Project Overview
This project is a complete data pipeline that extracts financial news articles from the web, stores them in a NoSQL database, and applies Natural Language Processing (NLP) techniques to build a mini search engine and analyze document similarity.

## 🚀 Features
1. **Web Crawling & Scraping:** Built with `BeautifulSoup` to extract URLs, titles, dates, and full-text content from financial news portals.
2. **Data Storage (NoSQL):** Integrates with **MongoDB** to store scraped data using a flexible schema. Includes automated Text Indexing for complex queries.
3. **Text Preprocessing:** Utilizes `NLTK` for tokenization, punctuation removal, and filtering out Greek and English stopwords.
4. **Mini Search Engine (TF-IDF):** Implements a search engine using `TfidfVectorizer` and **Cosine Similarity** to retrieve the top 3 most relevant articles based on user queries.
5. **Document Similarity & Data Viz:** Calculates pairwise document similarity across the entire dataset and visualizes the results using a `Seaborn` Heatmap.

## 🛠️ Technologies Used
* **Language:** Python
* **Web Scraping:** BeautifulSoup4, Requests
* **Database:** MongoDB, PyMongo
* **Machine Learning & NLP:** NLTK, Scikit-learn (TF-IDF, Cosine Similarity)
* **Data Visualization:** Matplotlib, Seaborn

## ⚙️ How to Run
1. Clone this repository.
2. Install the required dependencies:
Bash 

   pip install -r requirements.txt
Ensure MongoDB is installed and running locally on port 27017.

Run the scraper to populate the database:

Bash

python3 scraper.py

Open the Jupyter Notebook to view the NLP analysis and the Heatmap:

jupyter notebook NLP_analysis.ipynb

📊 Results & Visualization
The pipeline successfully processes raw HTML into structured TF-IDF vectors. The generated Heatmap highlights semantic similarities between articles (e.g., matching articles about financial indexes and market trends with high cosine similarity scores).

## 🧪 Search Engine Evaluation: Manual vs. Automated Models

To validate the Information Retrieval process, I compared a mathematical manual calculation of TF-IDF (using the `lnc.ltn` weighting scheme) against MongoDB's native Text Search and Python's `scikit-learn`.

| Rank | Manual Calculation (lnc.ltn) | MongoDB (Text Search) | Python (Scikit-Learn) |
| :---: | :--- | :--- | :--- |
| **1st** | Document 4 (0.456) | Document 4 (1.066) | Document 2 (0.401) |
| **2nd** | Document 3 (0.419) | Document 2 (0.916) | Document 3 (0.192) |
| **3rd** | Document 2 (0.181) | Document 3 (0.555) | Document 4 (0.174) |
| **4th** | Document 1 (0.000) | Document 1 (Not Returned) | Document 1 (0.000) |

**Key Takeaway:** 
The discrepancy in the automated rankings perfectly highlights the critical role of **Text Preprocessing (Stemming)** in non-English languages. The manual method strictly grouped word roots (e.g., "διαχείριση" and "διαχείρισή"), leading to high semantic accuracy. Conversely, the automated scripts running without a dedicated Greek stemmer defaulted to exact character matching, heavily penalizing relevant documents for containing different grammatical suffixes or accents. A powerful reminder that a machine learning model is only as robust as its preprocessing pipeline.

Developed by Thea Balanou
