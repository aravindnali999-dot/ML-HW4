\# CS5710 Machine Learning — Homework 4



\*\*Student Name:\*\* Bala Aravind Nali

\*\*Course:\*\* CS5710 Machine Learning

\*\*Semester:\*\* Spring 2026



\---



\## 📌 Assignment Overview



This assignment covers:



\* Hierarchical Clustering (MIN \& Average Link)

\* K-Means Clustering

\* NLP Concepts (Tokenization, Ambiguity, POS Tagging)

\* NLP Implementation using Python (spaCy \& NLTK)



\---



\## 📂 Repository Contents



\* `partA.md` → Clustering calculations and results

\* `partB.md` → Short answer theory questions

\* `partC\_Q1.py` → NLP preprocessing

\* `partC\_Q2.py` → NER + ambiguity detection



\---



\## ⚙️ Requirements



Install dependencies before running:



```bash

pip install spacy nltk

python -m spacy download en\_core\_web\_sm

```



\---



\## ▶️ How to Run



\### Run Part C Q1:



```bash

python partC\_Q1.py

```



\### Run Part C Q2:



```bash

python partC\_Q2.py

```



\---



\## 🧠 Key Concepts



\* Hierarchical clustering builds nested clusters using distance metrics

\* K-means partitions data into K groups using centroids

\* NLP preprocessing improves text quality for analysis

\* Named Entity Recognition identifies real-world entities



\---



\## ✅ Conclusion



This assignment demonstrates both theoretical understanding and practical implementation of clustering and NLP techniques using Python.



\---



\# Part A — Clustering



\## Q1: Hierarchical Clustering



\* Distance metric: Euclidean distance

\* Methods used:



&#x20; \* MIN (Single Link)

&#x20; \* Average Link



\### Key Observations:



\* MIN → chaining effect

\* Average → compact clusters



\---



\## Q2: K-Means Clustering



\* K = 3

\* Initial centroids:



&#x20; \* (2,1), (4,1), (5,1)



\### Final Clusters:



\* Cluster 1 → (2,1), (3,1), (1,3)

\* Cluster 2 → (4,1), (3,3)

\* Cluster 3 → (5,1), (6,7), (2,5)



\---



\# Part B — Short Answers



\## Q1



Agglomerative → bottom-up clustering

Divisive → top-down clustering

Agglomerative is more commonly used due to simplicity



\---



\## Q2



\* Inter-cluster distance → maximized

\* Intra-cluster distance → minimized



\---



\## Q3



\* Single link → minimum distance

\* Complete link → maximum distance

\* Average link → mean distance



Single-link:



\* Strength → detects arbitrary shapes

\* Weakness → chaining effect



\---



\## Q4



Tokenization → splitting text into words



Stemming vs Lemmatization:



\* Stemming → faster, less accurate

\* Lemmatization → slower, more accurate



\---



\## Q5



Word ambiguity → multiple meanings (bank)

Pronoun ambiguity → unclear reference



\---



\## Q6



POS tagging depends on context



Example:

"She saw the man with a telescope"





import nltk

import spacy

from nltk.corpus import stopwords



nltk.download('stopwords')

nlp = spacy.load("en\_core\_web\_sm")



text = "John enjoys playing football while Mary loves reading books in the library."



doc = nlp(text)

stop\_words = set(stopwords.words('english'))



processed\_tokens = \[]



for token in doc:

&#x20;   if token.text.lower() not in stop\_words and token.is\_alpha:

&#x20;       if token.pos\_ in \['NOUN', 'VERB']:

&#x20;           processed\_tokens.append(token.lemma\_)



print("Processed Tokens:", processed\_tokens)



**partC\_Q2.py**



import spacy



nlp = spacy.load("en\_core\_web\_sm")



text = "Chris met Alex at Apple headquarters in California. He told him about the new iPhone launch."



doc = nlp(text)



print("Named Entities:")

for ent in doc.ents:

&#x20;   print(ent.text, "-", ent.label\_)



pronouns = \["he", "she", "they", "him", "her", "them"]



for token in doc:

&#x20;   if token.text.lower() in pronouns:

&#x20;       print("\\nWarning: Possible pronoun ambiguity detected!")

&#x20;       break





