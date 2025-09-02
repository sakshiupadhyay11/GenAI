#pip install sentence-transformers
from sentence_transformers import SentenceTransformer
model= SentenceTransformer('all-MiniLM-L6-v2')
text='What are the symptoms of pneumonia?'
embedding =model.encode(text)
print('Embedding shape',len(embedding))