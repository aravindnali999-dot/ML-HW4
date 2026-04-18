import spacy

nlp = spacy.load("en_core_web_sm")

text = "Chris met Alex at Apple headquarters in California. He told him about the new iPhone launch."

doc = nlp(text)

print("Named Entities:")
for ent in doc.ents:
    print(ent.text, "-", ent.label_)

pronouns = ["he", "she", "they", "him", "her", "them"]

for token in doc:
    if token.text.lower() in pronouns:
        print("\nWarning: Possible pronoun ambiguity detected!")
        break
