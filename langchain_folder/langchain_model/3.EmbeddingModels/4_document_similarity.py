from langchain_huggingface import HuggingFaceEmbeddings # type: ignore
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

doc_embeddings = embedding.embed_documents(documents)
query_embedding=embedding.embed_query(query)

scores=cosine_similarity([query_embedding],doc_embeddings)[0]
index , score=sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("similarity score is :",score)

