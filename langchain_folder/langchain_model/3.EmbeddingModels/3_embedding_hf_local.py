from langchain_huggingface import HuggingFaceEmbeddings # type: ignore


#text embedding
"""
embedding= HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
text="Mp is the heart of India"
vector =embedding.embed_query(text)
print(str(vector))
"""

#embedding documents
embedding= HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
documents=["Mp is the heart of India",
           'bhopal is the city of lack',
           'Delhi is the capital of India']
vector =embedding.embed_documents(documents)
print(str(vector))
