from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity 

documents=[    "The capital of France is Paris.",
    "Dogs are loyal animals that often serve as pets.",
    "Python is a popular programming language for data science.",
    "Mount Everest is the highest mountain in the world.",
    "Tesla is known for its electric vehicles and innovations in AI.",
    "Shakespeare wrote many famous plays, including Hamlet and Macbeth.",
    "Photosynthesis is the process by which plants make their food.",
    "The human brain has billions of neurons.",
    "SpaceX is working to colonize Mars.",
    "The Great Wall of China was built to protect against invasions."
]

model=SentenceTransformer("BAAI/bge-base-en-v1.5")
query="what is the capital of france?"

formatted_query=f'Represent this sentence for retrieval: {query}'
query_embedding=model.encode(formatted_query)

formatted_doc=[f'Represent this sentence for retrieval: {doc}' for doc in documents]
doc_embedding=model.encode(formatted_doc)


#using cosine similarity
scores=cosine_similarity([query_embedding],doc_embedding)[0]

index,score=sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]
print(query)
print(documents[index])
print('similarity score is ',score)



"""from langchain_huggingface import HuggingFaceEmbeddings # type: ignore
from sklearn.metrics.pairwise import cosine_similarity # type: ignore

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
documents=[    "The capital of France is Paris.",
    "Dogs are loyal animals that often serve as pets.",
    "Python is a popular programming language for data science.",
    "Mount Everest is the highest mountain in the world.",
    "Tesla is known for its electric vehicles and innovations in AI.",
    "Shakespeare wrote many famous plays, including Hamlet and Macbeth.",
    "Photosynthesis is the process by which plants make their food.",
    "The human brain has billions of neurons.",
    "SpaceX is working to colonize Mars.",
    "The Great Wall of China was built to protect against invasions."
]
query="what is the capital of france?"
BAAI/bge-base-en-v1.5
doc_embeddings = embedding.embed_documents(documents)
query_embedding=embedding.embed_query(query)

scores=cosine_similarity([query_embedding],doc_embeddings)[0]
index , score=sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("similarity score is :",score)

"""

"""#pip install sentence-transformers
from sentence_transformers import SentenceTransformer
model= SentenceTransformer('all-MiniLM-L6-v2')
text='What are the symptoms of pneumonia?'
embedding =model.encode(text)
print('Embedding shape',len(embedding))"""