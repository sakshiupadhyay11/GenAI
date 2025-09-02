from sentence_transformers import SentenceTransformer
model=SentenceTransformer('BAAI/bge-base-en-v1.5')
query='What are the symptoms of pneumonia?'
formatted_query=f'Represent this sentence for retrieval: {query}'
embedding=model.encode(formatted_query)
print('Embedding shape :',len(embedding))