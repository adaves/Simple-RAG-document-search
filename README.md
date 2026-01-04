# Document Search Engine

## What it does: 
This app loads all text files in the parent directory, uses TF-IDF vectorizer, and allows the user to query their data. and return the top 3 matches. 

# Github repo link


## Demo

1. App ouput:

(venv) adamdaves@Adams-Macintosh dec.26.2025 % python3 doc_search.py
Enter your query: fox
File name: text3.txt    |    score = 0.254
File name: text3.txt    |    score = 0.000
File name: text1.txt    |    score = 0.000
5 files loaded.
Text related to your query:  The quick brown fox jumps over the lazy dog, testing every letter in the alphabet


2. App output:

(venv) adamdaves@Adams-Macintosh dec.26.2025 % python3 doc_search.py
Enter your query: python 
File name: text1.txt    |    score = 0.336
File name: text3.txt    |    score = 0.000
File name: text3.txt    |    score = 0.000
5 files loaded.
Text related to your query:  This file will be loaded by my python script and parsed


3. App output:

(venv) adamdaves@Adams-Macintosh dec.26.2025 % python3 doc_search.py
Enter your query: the
File name: text3.txt    |    score = 0.524
File name: text1.txt    |    score = 0.254
File name: text1.txt    |    score = 0.237
5 files loaded.
Text related to your query:  The quick brown fox jumps over the lazy dog, testing every letter in the alphabet


## How to run
1. Put text documents in same directory as app.
2. python3 doc_search.py
