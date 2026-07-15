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

Developed by Thea Balanou
