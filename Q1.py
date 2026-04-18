import nltk
import spacy
from nltk.corpus import stopwords

nltk.download('stopwords')
nlp = spacy.load("en_core_web_sm")

text = "John enjoys playing football while Mary loves reading books in the library."

doc = nlp(text)
stop_words = set(stopwords.words('english'))

processed_tokens = []

for token in doc:
    if token.text.lower() not in stop_words and token.is_alpha:
        if token.pos_ in ['NOUN', 'VERB']:
            processed_tokens.append(token.lemma_)

print("Processed Tokens:", processed_tokens)
