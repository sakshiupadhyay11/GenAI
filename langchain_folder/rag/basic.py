from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import json


def chunk_document(text:str, chunk_size:int=500,chunk_overlap:int=50):
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=['\n\n','\n','.',' ', '']
    )
    return splitter.split_text(text)

#reading text from pdf
pdf_path="/home/my/Downloads/genai-principles.pdf"
def extract_text_from_pdf(pdf_path):
    reader=PdfReader(pdf_path)
    full_text=''
    for page in reader.pages:
        full_text  += page.extract_text()+'\n'
    return full_text
pdf_text=extract_text_from_pdf(pdf_path) 


#chunking
chunks=chunk_document(pdf_text)
print('Total chunks: ',len(chunks))
for i,chunk in enumerate(chunks):
    print(f'chunk {i+1}: ',chunk)



#embedding
model=SentenceTransformer('BAAI/bge-base-en-v1.5')
def embed_chunks(chunks):
    return [model.encode(f'Represent this sentence for retrieval: {chunk}').tolist() for chunk in chunks]

embedded_docs=[
    {"text":chunk, 'embedding':embedding}
    for chunk,embedding in zip(chunks,embed_chunks(chunks))
]
print("Sample Embedded chunk: ")
print(embedded_docs[0])

with open("embedded_chunks.json", "w") as f:
    json.dump(embedded_docs, f, indent=2)

#cromadb database
chroma_client =chromadb.Client(Settings())
collection=chroma_client.get_or_create_collection(name='genai_chunks')

ids=[f"chunk_{i}" for i in  range(len(embedded_docs))]
documents=[doc['text'] for doc in embedded_docs]
embeddings=[doc["embedding"] for doc in embedded_docs]


collection.add(
    documents=documents,
    embeddings=embeddings,
    ids=ids
)


print(f"\nInserted {len(documents)} chunks into chromadb \n")

query="What are the core principles of generative AI?"

query_embedding = model.encode(f"Represent this sentence for retrieval: {query}").tolist()

results=collection.query(
    query_embeddings=[query_embedding],
    n_results=3 
    )

print("Top matching chunks")
for i , doc in enumerate(results['documents'][0]):
    print(f"\n-- chunk {i+1}----\n{doc}\n")

#pip install pypdf2   
# pip install langchain sentence-transformers tiktoken 