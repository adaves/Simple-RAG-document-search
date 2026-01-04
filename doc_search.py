from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

script_dir = Path(__file__).parent.resolve()	# absolute path to script

# data_dir = script_dir / "data" # relative to script, creates Path

# old list comprehension to read in all text files, but it does not chunk the results
# docs = [p.read_text(encoding="utf-8").split('. ') for p in script_dir.glob("*.txt")]

# new list comprehension to read in all text files and chunk the results
docs = [sentence.strip() for path in script_dir.glob("*.txt") for content in [path.read_text(encoding="utf-8")] for sentence in content.split('.') if sentence.strip()]

# or use this one --> data_dir = script_dir.parent / "data"	# one level up from script

texts = {}
count = 0
chunks = []
chunk_sources = []
# load complete file contents into dictionary
for file_path in script_dir.glob("*.txt"):
    texts[file_path.name] = file_path.read_text(encoding="utf-8")
    filename = file_path.name
    content = file_path.read_text()
    sentences = content.split('.')
    for sentence in sentences:
        if sentence.strip():	# skip empty
            chunks.append(sentence.strip())
            chunk_sources.append(filename)

    if texts.keys is not None:
        count += 1

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(docs)

query = input("Enter your query: ")
query_vec = vectorizer.transform([query])

scores = cosine_similarity(query_vec, tfidf_matrix)[0]
best_doc_idx = np.argmax(scores)

# Top k values to return to user
k = 3
top_idx = scores.argsort()[::-1][:k]

for i in top_idx:
    print(f"File name: {chunk_sources[i]}    |    score = {scores[i]:.3f}")

print(f'{count} files loaded.')
print('Text related to your query: ', docs[best_doc_idx])
