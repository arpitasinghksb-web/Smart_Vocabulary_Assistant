#  Smart Vocabulary Assistant using NLP

> An end-to-end NLP application that automatically extracts difficult and unique words from articles, blogs, news, and research papers, and provides their meanings to improve reading comprehension.


<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python">
  <img src="https://img.shields.io/badge/NLP-NLTK-green">
  <img src="https://img.shields.io/badge/UI-Streamlit-red">
  <img src="https://img.shields.io/badge/License-MIT-yellow">
</p>

---

##  Project Overview

Reading articles, blogs, research papers, and news often becomes difficult because of unfamiliar vocabulary. Looking up each word manually interrupts the reading flow.

**Smart Vocabulary Assistant** solves this problem by automatically identifying difficult and unique words from a given text and displaying their meanings in an easy-to-read interface.

---

##  Features

-  Analyze articles, blogs, news, and research papers
-  Extract unique and meaningful vocabulary
-  Text preprocessing using NLTK
-  Remove stopwords and punctuation
-  Retrieve dictionary meanings using WordNet
-  Interactive Streamlit web application
-  Fast and lightweight text processing

---

## Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| NLP | NLTK, WordNet |
| Web App | Streamlit |
| Libraries | Pandas, Regex |
| Version Control | Git & GitHub |

---

##  Project Architecture

<p align="center">
<img src="assets/architecture.png" width="850">
</p>

---

##  Project Structure

```text
Smart-Vocabulary-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── assets/
│   ├── architecture.png
│   ├── home_page.png
│   └── output_page.png
│
├── data/
│   ├── sample_article.txt
│   └── sample_research_paper.pdf
│
├── src/
│   ├── preprocessing.py
│   ├── tokenizer.py
│   ├── vocabulary.py
│   ├── dictionary.py
│   ├── pdf_reader.py
│   └── utils.py
│
├── outputs/
│
└── notebooks/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/your-username/Smart-Vocabulary-Assistant.git
```

Move into the project directory

```bash
cd Smart-Vocabulary-Assistant
```

Install the required libraries

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

##  How It Works

1. Paste a paragraph or upload a PDF.
2. The application preprocesses the text.
3. It tokenizes the content into words.
4. Stopwords and punctuation are removed.
5. Unique vocabulary is extracted.
6. WordNet retrieves the meanings.
7. Results are displayed in a Streamlit interface.

---

##  Application Screenshots

### Home Page

<p align="center">
<img src="assets/home_page.png" width="850">
</p>

### Output Page

<p align="center">
<img src="assets/output_page.png" width="850">
</p>

---

##  Future Enhancements

-  PDF document support
-  Multi-language translation
-  Word pronunciation
-  Synonyms and antonyms
-  AI-powered word explanations
-  Vocabulary history
-  Export results to CSV
-  Vocabulary quiz generation

---

##  Skills Demonstrated

- Natural Language Processing
- Text Preprocessing
- Tokenization
- Stopword Removal
- WordNet Integration
- Streamlit Development
- Python Programming
- Software Project Structure
- Git & GitHub

---

##  Contributing

Contributions are welcome.

Feel free to fork the repository, improve the project, and submit a pull request.

---

##  License

This project is licensed under the MIT License.

---

##  Author

**Arpita Singh**

GitHub: https://github.com/your-username

LinkedIn: https://linkedin.com/in/your-linkedin

---

 If you found this project useful, consider giving it a star!